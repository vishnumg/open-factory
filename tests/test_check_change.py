"""The software factory's script that says who must look at a change."""

import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).parents[1] / "software/skills/check-the-change/check_change.py"
WORKFLOW = ".github/workflows/ci.yml"
JS_TESTS = "test('adds', () => {});\ntest('subtracts', () => {});\n"


@pytest.fixture
def check(tmp_path):
    """Commits the files before and after a change, and runs the script on it. None deletes a file."""

    def git(*command):
        settings = ["-c", "user.name=T", "-c", "user.email=t@example.com", "-c", "commit.gpgsign=false"]
        subprocess.run(["git", *settings, *command], cwd=tmp_path, check=True, capture_output=True)

    def commit(files):
        for name, text in files.items():
            path = tmp_path / name
            if text is None:
                path.unlink()
            else:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)
        git("add", "-A")
        git("commit", "-q", "--allow-empty", "-m", "x")

    def run(before, after, base="base", head="HEAD"):
        git("init", "-q")
        commit({"README.md": "x\n", **before})
        git("branch", "base")
        commit(after)
        done = subprocess.run([sys.executable, SCRIPT, base, head], cwd=tmp_path, capture_output=True, text=True)
        return done.returncode, done.stdout

    return run


@pytest.mark.parametrize(
    "before, after",
    [
        ({"src/a.ts": "let a = 1;\n"}, {"src/a.ts": "let a = 2;\n"}),
        ({}, {"docs/specs/login.md": "Use bcrypt for the password.\n"}),
        ({}, {"src/author.ts": "export const author = 'x';\n", "src/tokenizer.py": "token = next(tokens)\n"}),
        ({}, {WORKFLOW: "on: push\n"}),
        ({"src/index.ts": "export { a } from './a';\n"}, {"src/index.ts": "export { a } from './a';\nexport { b } from './b';\n"}),
        ({"tests/a.test.ts": JS_TESTS}, {"tests/a.test.ts": None, "tests/b.test.ts": JS_TESTS}),
        ({"tests/a.test.ts": JS_TESTS}, {"tests/a.test.ts": JS_TESTS + "test('more', () => {});\n"}),
        ({"src/a.ts": "if (/x/.test('a')) go();\n"}, {"src/a.ts": "go();\n"}),
        ({}, {".env.example": "PORT=1\n"}),
    ],
)
def test_the_reviewer_decides(check, before, after):
    code, said = check(before, after)
    assert (code, said.splitlines()[-1]) == (0, "result: reviewer decides"), said


@pytest.mark.parametrize(
    "area, before, after",
    [
        ("database", {}, {"db/migrations/0002_more.py": "x = 1\n"}),
        ("database", {}, {"src/store.ts": "db.run('ALTER TABLE users ADD age INT');\n"}),
        ("sign-in", {}, {"src/auth/session.ts": "let a = 1;\n"}),
        ("sign-in", {}, {"src/user-login.ts": "let a = 1;\n"}),
        ("sign-in", {}, {"src/UserLogin.tsx": "let a = 1;\n"}),
        ("sign-in", {"a.py": "@login_required\ndef f(): ...\n"}, {"a.py": "def f(): ...\n"}),
        ("billing", {}, {"src/shop.ts": "import Stripe from 'stripe';\n"}),
        ("secrets", {}, {".env": "A=1\n"}),
        ("secrets", {}, {"tests/a.test.ts": "const k = 'ghp_" + "a" * 36 + "';\n"}),
        ("public API", {"openapi.yaml": "a: 1\n"}, {"openapi.yaml": "a: 2\n"}),
        ("public API", {"src/index.ts": "export { a } from './a';\n"}, {"src/index.ts": "\n"}),
        ("public API", {"src/s.ts": "app.get('/users', f);\n"}, {"src/s.ts": "app.get('/people', f);\n"}),
        ("automatic checks", {WORKFLOW: "on: push\n"}, {WORKFLOW: "on: [push]\n"}),
        ("automatic checks", {WORKFLOW: "on: push\n"}, {WORKFLOW: None}),
        ("automatic checks", {WORKFLOW: "on: push\n"}, {".github/workflows/deploy.yml": "on: push\n"}),
    ],
)
def test_the_owner_must_look(check, area, before, after):
    code, said = check(before, after)
    assert (code, said.splitlines()[-1]) == (3, "result: owner must look"), said
    assert f"- {area}" in said


def test_a_key_is_not_printed(check):
    key = "ghp_" + "a" * 36
    assert key not in check({}, {"src/a.ts": f"const k = '{key}';\n"})[1]


@pytest.mark.parametrize(
    "name, before, after",
    [
        ("tests/a.test.ts", JS_TESTS, None),
        ("tests/a.test.ts", JS_TESTS, "test('adds', () => {});\n"),
        ("tests/a.test.ts", JS_TESTS, JS_TESTS.replace("test('adds'", "test.skip('adds'")),
        ("tests/a.test.ts", JS_TESTS, JS_TESTS.replace("test('adds'", "test.only('adds'")),
        ("tests/test_a.py", "def test_a(): ...\n", "import pytest\n@pytest.mark.skip\ndef test_a(): ...\n"),
        ("tests/test_a.py", "def test_a(): ...\ndef test_b(): ...\n", "def test_a(): ...\n"),
        ("a_test.go", "func TestA(t *testing.T) {\n}\n", "func TestA(t *testing.T) {\n\tt.Skip()\n}\n"),
        ("src/lib.rs", "#[test]\nfn a() {}\n", "\n"),
        ("src/lib.rs", "#[test]\nfn a() {}\n", "#[test]\n#[ignore]\nfn a() {}\n"),
        ("src/ATest.java", "@Test\nvoid a() {}\n", "@Disabled\n@Test\nvoid a() {}\n"),
    ],
)
def test_lost_tests_go_back(check, name, before, after):
    code, said = check({name: before}, {name: after})
    assert (code, said.splitlines()[-1]) == (4, "result: back to the author"), said


def test_a_new_test_may_skip_itself(check):
    code, said = check({"a.test.ts": JS_TESTS}, {"b.test.ts": "test.skip('needs a camera', () => {});\n"})
    assert code == 0 and "switch tests off" in said


def test_a_replaced_test_is_shown_to_the_reviewer(check):
    code, said = check({"a.test.ts": JS_TESTS}, {"a.test.ts": JS_TESTS.replace("adds", "runs")})
    assert code == 0 and "adds" in said


def test_lost_tests_do_not_hide_what_the_owner_must_see(check):
    code, said = check({"a.test.ts": JS_TESTS}, {"a.test.ts": None, "src/auth.ts": "let a = 1;\n"})
    assert code == 4 and "then owner must look" in said and "sign-in" in said


def test_a_change_it_cannot_read_goes_to_the_owner(check):
    code, said = check({}, {}, base="nothing-here")
    assert code == 1 and "result: owner must look" in said


def test_strange_names_and_binary_files(check):
    code, said = check({"a b.ts": "let a = 1;\n"}, {"a b.ts": "let a = 2;\n", "ü.bin": "\0\1", "[x].ts": "let b = 1;\n"})
    assert code == 0, said
