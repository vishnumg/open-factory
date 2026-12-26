"""Says who must look at a change: the author again, the owner, or only the reviewer.

Usage, in the project's checkout: python3 check_change.py BASE HEAD
BASE is the branch it will be merged into, such as origin/main.

The last line is the result, and the exit code says the same:

  0  result: reviewer decides
  3  result: owner must look
  4  result: back to the author
  1  result: owner must look (the script could not read the change)

It reads names and patterns, not meaning. So it can miss something, and the reviewer still
looks. What it does find, nobody but the owner or the plan can wave through.
"""

import re
import subprocess
import sys
from collections import Counter
from dataclasses import dataclass, field

REVIEWER, FAILED, OWNER, AUTHOR = 0, 1, 3, 4

DOCS = re.compile(r"\.(md|mdx|rst|adoc|txt)$|(^|/)(LICENSE|CHANGELOG)[^/]*$", re.I)
LOCKS = re.compile(
    r"(^|/)(package-lock\.json|npm-shrinkwrap\.json|pnpm-lock\.yaml|yarn\.lock|bun\.lock|uv\.lock"
    r"|poetry\.lock|Pipfile\.lock|Cargo\.lock|go\.sum|Gemfile\.lock|composer\.lock)$"
)
TESTS = re.compile(
    r"(^|/)(tests?|__tests__|spec|e2e|testdata|fixtures|__snapshots__)/"
    r"|(^|/)(test_[^/]+|conftest)\.py$|_test\.(py|go)$|_spec\.rb$|\.(test|spec)\.[cm]?[jt]sx?$"
    r"|Tests?\.(java|kt|cs|php|swift)$",
)
CHECKS = re.compile(
    r"^\.github/(workflows|actions)/|^\.gitlab-ci\.yml$|^\.gitlab/ci/|^\.circleci/|^\.buildkite/"
    r"|(^|/)(azure-pipelines|bitbucket-pipelines|\.travis)\.yml$|(^|/)Jenkinsfile$"
    r"|(^|/)CODEOWNERS$|^\.pre-commit-config\.yaml$|^\.husky/|^lefthook\.ya?ml$"
)
# These can switch a check off, but they change for good reasons too.
SETTINGS = re.compile(
    r"(^|/)(\.?eslint(rc|\.config)[^/]*|biome\.jsonc?|tsconfig[^/]*\.json|pytest\.ini|tox\.ini"
    r"|\.?ruff\.toml|mypy\.ini|(jest|vitest|playwright|cypress)\.config\.[^/]+|clippy\.toml"
    r"|\.golangci\.ya?ml|\.rubocop\.yml)$"
)


def words(*names: str) -> str:
    """A folder or a file with one of these words in its name: auth/, user-login.ts, OAuthClient.java."""
    either = "|".join(names)
    return rf"(?:^|[/_.\-])(?:{either})(?:$|[/_.\-A-Z])|(?<=[a-z])(?:{'|'.join(n.capitalize() for n in names)})(?=$|[_.\-A-Z/])"


@dataclass
class Area:
    """Something only the owner may let through."""

    name: str
    path: re.Pattern
    line: re.Pattern | None = None


AREAS = [
    Area(
        "database",
        re.compile(
            r"(^|/)(migrations?|alembic|flyway|liquibase)/|\.sql$|(^|/)schema\.(prisma|rb)$"
            r"|(^|/)drizzle/"
        ),
        re.compile(
            r"\b(CREATE|ALTER|DROP|TRUNCATE|RENAME)\s+(TABLE|INDEX|COLUMN|DATABASE|SCHEMA|TYPE)\b"
            r"|\bDELETE\s+FROM\b|\.createObjectStore\(|\.deleteObjectStore\(",
            re.I,
        ),
    ),
    Area(
        "sign-in and permissions",
        re.compile(
            words(
                "auth", "oauth", "oauth2", "oidc", "saml", "sso", "login", "signin", "signup", "logout",
                "authentication", "authorization", "password", "passwords", "permission", "permissions",
                "rbac", "acl", "credentials",
            )
        ),
        re.compile(
            r"\b(bcrypt|argon2|scrypt|pbkdf2|jsonwebtoken|jwt|passport|next-auth|authlib|oauth2?)\b"
            r"|\b(set_?cookie|csrf\w*|cors\w*|Access-Control-Allow-\w+|WWW-Authenticate)\b"
            r"|\b(login_required|permission_required|isAdmin|is_admin|has_?permission|check_?password"
            r"|hash_?password|verify_?password|require_?auth|is_?authenticated)\b",
            re.I,
        ),
    ),
    Area(
        "billing",
        re.compile(words("billing", "payment", "payments", "invoice", "invoices", "checkout", "stripe", "paypal")),
        re.compile(r"\b(stripe|paypal|braintree|razorpay|adyen|paddle|lemonsqueezy)\b", re.I),
    ),
    Area(
        "secrets",
        re.compile(r"(^|/)\.env(\.(?!example$|sample$|template$)[^/]+)?$|\.(pem|key|p12|pfx|jks|keystore)$|(^|/)id_(rsa|ed25519)$"),
        re.compile(
            r"-----BEGIN [A-Z ]*PRIVATE KEY-----|\bAKIA[0-9A-Z]{16}\b|\bgh[pousr]_\w{30,}|\bgithub_pat_\w{30,}"
            r"|\bsk-[\w-]{20,}|\bxox[abpr]-[\w-]{10,}"
            r"|(?i:(process\.env|os\.environ|getenv|env::var|ENV\[)\W{0,4}\w*(SECRET|TOKEN|PASSWORD|API_?KEY|PRIVATE_KEY))"
        ),
    ),
    Area(
        "public API",
        re.compile(r"(^|/)(openapi|swagger)[^/]*\.(ya?ml|json)$|\.proto$|\.graphqls?$"),
    ),
]
# Taking one of these away, or rewriting it, breaks whoever uses it. Adding one does not.
ENTRY = re.compile(r"(^|/)(index\.(d\.)?[cm]?[jt]s|__init__\.py|lib\.rs|mod\.ts)$")
EXPORTED = re.compile(r"^\s*(export\b|pub (use|mod|fn|struct|enum|trait|const|type)\b|from \S+ import|__all__|module\.exports)")
ROUTE = re.compile(
    r"\b(app|router|server|api|r|e|mux|blueprint|bp)\.(get|post|put|patch|delete|route|Handle(Func)?|GET|POST|PUT|PATCH|DELETE)"
    r"\(\s*[\"'`]/"
    r"|@(Get|Post|Put|Patch|Delete|Request)Mapping\b|\bpath\(\s*[\"']"
)

QUOTED = r"\s*\(\s*(?:\"((?:[^\"\\]|\\.)*)\"|'((?:[^'\\]|\\.)*)'|`((?:[^`\\]|\\.)*)`)"
JS = (
    re.compile(r"(?<![.\w$])x?(?:it|test|specify)(?:\.(?:only|skip|fixme|todo|failing|concurrent|serial|each\([^)]*\)))*" + QUOTED),
    re.compile(
        r"(?<![.\w$])(?:it|test|describe|context|suite|specify)(?:\.\w+)*\.(?:skip|only|todo|fixme)\b"
        r"|(?<![.\w$])(?:xit|xtest|xdescribe|fit|fdescribe)\s*\("
    ),
)
# For each kind of file: what a test looks like, and what switches one off.
LANGUAGES = {
    "py": (
        re.compile(r"^\s*(?:async\s+)?def\s+(test\w*)", re.M),
        re.compile(r"@(?:pytest\.mark\.(?:skip|skipif|xfail)|unittest\.(?:skip\w*|expectedFailure))|\bpytest\.(?:skip|xfail)\(|\.skipTest\("),
    ),
    "go": (re.compile(r"^func\s+((?:Test|Fuzz|Example)\w*)\(", re.M), re.compile(r"\b\w+\.Skip(?:f|Now)?\(")),
    "rs": (
        re.compile(r"#\[(?:\w+::)*test(?:\([^\]]*\))?\](?:\s*#\[[^\]]*\])*\s*(?:pub\s+)?(?:async\s+)?fn\s+(\w+)"),
        re.compile(r"#\[ignore\b"),
    ),
    "java": (
        re.compile(r"@(?:Test|ParameterizedTest)\b(?:\([^)]*\))?(?:\s*@\w+(?:\([^)]*\))?)*\s*(?:(?:public|private|internal|void|fun|suspend|final)\s+)*(`[^`]+`|\w+)\s*\("),
        re.compile(r"@(?:Disabled|Ignore)\b"),
    ),
    "cs": (
        re.compile(r"\[(?:Fact|Theory|Test|TestCase|TestMethod)\b[^\]]*\](?:\s*\[[^\]]*\])*\s*public\s+(?:async\s+)?[\w<>]+\s+(\w+)"),
        re.compile(r"\bSkip\s*=\s*\"|\[Ignore\b"),
    ),
    "rb": (re.compile(r"^\s*(?:it|specify)\s+[\"']([^\"']+)|^\s*def\s+(test_\w+)", re.M), re.compile(r"^\s*(?:xit|xdescribe|pending|skip)\b", re.M)),
}
LANGUAGES |= dict.fromkeys(("js", "jsx", "mjs", "cjs", "ts", "tsx", "mts", "cts"), JS) | {"kt": LANGUAGES["java"]}


@dataclass
class File:
    """One changed file. `before` or `after` is None when the file is not there."""

    before: str | None
    after: str | None
    added: list[str] = field(default_factory=list)
    removed: list[str] = field(default_factory=list)

    @property
    def path(self) -> str:
        return self.after or self.before or ""


def git(*command: str) -> str:
    done = subprocess.run(["git", "--literal-pathspecs", *command], capture_output=True, check=False)
    if done.returncode:
        raise RuntimeError(done.stderr.decode(errors="replace").strip() or f"git {command[0]} failed")
    return done.stdout.decode(errors="replace")


def changed_files(base: str, head: str) -> list[File]:
    parts = git("diff", "--name-status", "-z", "-M", base, head, "--").split("\0")
    files = []
    while parts and parts[0]:
        status = parts.pop(0)
        first = parts.pop(0)
        if status[0] in "RC":
            files.append(File(first if status[0] == "R" else None, parts.pop(0)))
        else:
            files.append(File(None if status == "A" else first, None if status == "D" else first))
    for file in files:
        names = sorted({name for name in (file.before, file.after) if name})
        inside = False
        for line in git("diff", "-U0", "-M", "--no-color", "--no-ext-diff", base, head, "--", *names).split("\n"):
            if line.startswith("diff --git "):
                inside = False
            elif line.startswith("@@"):
                inside = True
            elif inside and line.startswith("+"):
                file.added.append(line[1:])
            elif inside and line.startswith("-"):
                file.removed.append(line[1:])
    return files


def tests_in(commit: str, path: str | None) -> tuple[Counter, int]:
    """The names of the tests in a file, and how many marks switch one off."""
    kind = LANGUAGES.get((path or "").rsplit(".", 1)[-1])
    if not path or not kind:
        return Counter(), 0
    text = git("show", f"{commit}:{path}")
    names = Counter(next(filter(None, found.groups()), "?") for found in kind[0].finditer(text))
    return names, len(kind[1].findall(text))


def lost_tests(base: str, head: str, files: list[File]) -> tuple[list[str], list[str]]:
    """What sends the change back, and what the reviewer should look at."""
    before, after = Counter(), Counter()
    back, look = [], []
    for file in files:
        old, old_off = tests_in(base, file.before)
        new, new_off = tests_in(head, file.after)
        before += old
        after += new
        more = new_off - old_off
        if more > 0:
            # A new test may skip itself where it cannot run. An old one ran until now.
            mine = more <= (new - old).total()
            text = f"{file.path}: {more} more mark(s) that switch tests off"
            (look if mine else back).append(text + (", maybe only on the new tests" if mine else ""))
    # Counted over all files, so that a moved test is not a lost one.
    gone = sorted((before - after).elements())
    names = ", ".join(gone[:10]) + (f" and {len(gone) - 10} more" if len(gone) > 10 else "")
    fewer = before.total() - after.total()
    if fewer > 0:
        back.append(f"{fewer} test(s) fewer than before. No longer there: {names}")
    elif gone:
        look.append(f"tests renamed or replaced, so check that nothing they covered is lost: {names}")
    return back, look


def for_the_owner(base: str, files: list[File]) -> list[str]:
    found = []
    has_checks = any(CHECKS.search(path) for path in git("ls-tree", "-r", "--name-only", "-z", base).split("\0"))
    for file in files:
        paths = [path for path in (file.before, file.after) if path]
        # A project's first checks take nothing away.
        if any(CHECKS.search(path) for path in paths) and (file.before or has_checks):
            found.append(f"automatic checks: {file.path}")
        code = [p for p in paths if not (DOCS.search(p) or TESTS.search(p) or LOCKS.search(p))]
        for area in AREAS:
            # A key is a key, also in a test or a page of documentation.
            looked_at = paths if area.name == "secrets" else code
            if any(area.path.search(path) for path in looked_at):
                found.append(f"{area.name}: {file.path}")
            elif area.line and looked_at:
                line = next((line for line in file.added + file.removed if area.line.search(line)), None)
                if line is not None:
                    # The line itself may hold a key.
                    shown = "" if area.name == "secrets" else f": {line.strip()[:100]}"
                    found.append(f"{area.name}: {file.path}{shown}")
        if code and file.before:
            kept = {line.strip() for line in file.added}
            taken = [line.strip() for line in file.removed if line.strip() not in kept]
            entry = ENTRY.search(file.before)
            line = next((t for t in taken if ROUTE.search(t) or (entry and EXPORTED.search(t))), None)
            if line:
                found.append(f"public API: {file.path}, removed or rewritten: {line[:100]}")
    return found


def main(arguments: list[str]) -> int:
    if len(arguments) != 2:
        print(__doc__)
        print("result: owner must look (wrong use of the script)")
        return FAILED
    try:
        head = git("rev-parse", "--verify", f"{arguments[1]}^{{commit}}").strip()
        base = git("merge-base", arguments[0], head).strip()
        files = changed_files(base, head)
        back, look = lost_tests(base, head, files)
        owner = for_the_owner(base, files)
    except (RuntimeError, OSError, IndexError) as problem:
        print(f"could not read the change: {problem}")
        print("result: owner must look (the script could not read the change)")
        return FAILED

    look += [f"settings of a check, so say what they switch off: {f.path}" for f in files if SETTINGS.search(f.path)]
    print(f"commit {head}, {len(files)} file(s) changed since {base}")
    for title, lines in (("Tests lost", back), ("For the owner", owner), ("For the reviewer", look)):
        if lines:
            print(f"\n{title}:")
            print("\n".join(f"- {line}" for line in lines))
    print()
    if back:
        print("result: back to the author" + (", then owner must look" if owner else ""))
        return AUTHOR
    print("result: owner must look" if owner else "result: reviewer decides")
    return OWNER if owner else REVIEWER


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
