# software

`software` is a general [Open Factory Spec](https://github.com/warpdotdev/open-factory-spec)
0.1 factory. It builds and changes software projects of any kind (web apps,
CLIs, libraries, services), from requests to merged pull requests, and improves
itself. It uses nothing outside the specification, so any runtime that supports
the specification can load it (see [Runtimes](#runtimes)).

The factory knows how to build software in general. What is particular to one
project lives in that project's repository: its `CLAUDE.md` (or `AGENTS.md`),
README and CI configuration, which every worker reads first and follows. A new
project gets a `CLAUDE.md` in its first pull request.

## Structure

| Path | Contents |
| --- | --- |
| `factory.yaml` | The code forge, secrets, network policy, defaults for every worker, and the blueprint |
| `workers/<name>/worker.md` | One worker each: settings in the front matter, its prompt in the body |
| `stages/<name>.md` | Prompts for the blueprint's stages |
| `skills/check-the-change/` | A script that says which changes need you, see [The script](#the-script) |
| `skills/<name>/SKILL.md` | Knowledge shared by every worker: translating a request into precise terms, starting a project, fixing a bug, proving a change works, verifying a web app or a CLI, writing `CLAUDE.md`, feature specs and decision records |
| `automations/weekly-improvement/` | Starts an improvement round every Monday, see [Improvement rounds](#improvement-rounds) |
| `runners/general.yaml` | The sandbox: the Dev Containers universal image (Node.js, Python, Go, Java, .NET, Ruby, PHP, C++, git, `gh`) |
| `scorers/<name>/scorer.md` | Judges of each step and of the whole task, see [Scores](#scores) |

## Workflow

The foreman drives the blueprint:

```text
start → triage ─┬─ small, clear change ──────► implement → review → merge → handoff → end
                ├─ new project, design choices     ▲          │       │
                │       └──► plan ─────────────────┤          │       │
                │                                  ├─ FAIL ───┘       │
                │                                  └─ next slice, or ─┘
                │                                     a broken merge
                └─ question or unclear ─────────────────────────────► handoff

every Monday → improve ─┬─ pull request ► review → merge → handoff → end
                        └─ nothing to improve ───────────► handoff
```

| Stage | Worker | Purpose |
| --- | --- | --- |
| `triage` | `triage` | Translates the request into precise terms, finds the project's stack, checks, feature specs and decision records, checks that the default branch works, and picks the route |
| `plan` | `plan` | For new projects and real design choices: the approach, acceptance criteria with a number for the largest case, verification, changes to specs and records, and the slices |
| `implement` | `implement` | Builds one slice as a pull request, with tests that were seen to fail without it, and the results of the checks |
| `review` | `review` | Writes its own checks, runs the change, also at full size, tries to break it, and gives one verdict on one exact commit |
| `merge` | `review` | Tries that commit together with the newest default branch, merges it, checks the default branch, and reverts the merge if it broke something |
| `handoff` | `foreman` | Reports what was merged, how to try it and what was not checked |
| `improve` | `improve` | Changes one thing about this factory and measures whether it got better |

### When it asks you

Three gates wait for a person, and only then:

- **`plan-approval`** opens for a new project, a product choice only you can
  make, or a plan that replaces an earlier decision record.
- **`try-it`** opens for the first version of a new project, and when something decisive
  can only be checked by you, such as a real camera. Review gives you one command or link
  and one to three things to do. You answer that it works, or what you saw. Nothing more is
  built until then.
- **`approval`** opens when review answers `HUMAN`: the script below says so, a revert would
  not undo the change, it is sensitive, it changes
  something you decided, it was sent back three times, it changes how the
  factory is measured or overseen, or it repairs a proven fault of the factory
  that no test task shows. Approving also merges it.

| Verdict | Next |
| --- | --- |
| `PASS`, `PASS+NOTES` | `merge`, without a person; notes go in the reply |
| `FAIL`, `FAIL+NOTES` | Back to `implement` with the findings |
| `HUMAN` | The `approval` gate waits for you |

#### The script

`check_change.py` reads each change by names and patterns, before its pull request opens, in
review, and before the merge. The reviewer can ask you more often than it does, and never less.

| What it finds | What happens |
| --- | --- |
| The database's structure, sign-in and permissions, billing, secrets, a public API that lost or changed something, automatic checks (not a project's first ones) | You must look |
| Tests that are gone or switched off | Back to `implement`, unless the plan or your request says so |
| It cannot read the change | You must look |

It can miss a sensitive change under an innocent name, so the reviewer still looks. Its
tests are in `tests/` at the top of this repository.

> **It merges without you.** The script and the limits work inside the factory, and
> every stage worker holds `GITHUB_TOKEN`. Branch protection on GitHub is the only
> hard stop. The workers cannot set it, so the reply to a new project's first task has the link.

### When GitHub leaves the merge to you

If branch protection asks for a person, the task hands off with the pull request
still open and says so. Merge it when you are ready. With ofr, the task hears of
the merge within about a minute, checks the default branch, and starts the next
slice by itself. In a runtime without `follow_pull_request`, start a new task for
what the reply lists as Remaining.

### Scores

Judges grade every task, and improvement rounds learn from their grades. A judge reads
the transcripts. It has no access to the project, and its grade never stops or merges
anything.

| Scorer | Grades | When | Model |
| --- | --- | --- | --- |
| `triage-quality` | Was the request understood, are the findings grounded in the code, is the route right? | After each triage | Sonnet |
| `plan-quality` | Can it be built and tested as written, and was the owner asked exactly when needed? | After each plan | Sonnet |
| `change-quality` | Is the change focused, tested and checked? | After each implement run | Sonnet |
| `review-verdict` | **Were the verdicts right?** A PASS merges code. | At the end, knowing what happened after each verdict | Opus |
| `task-outcome` | Did the requester get everything they asked for? | At the end | Sonnet |

The labels name what went wrong, such as `missed-a-problem` or `did-not-run-it` for a verdict,
so that rounds can count causes. Each has a number too, because the specification asks for
one, but only 1.0 passes. A task that breaks off has no grades from the end, and
`no-verdict` means that there was nothing to review. `not-judged` means that the judge could
not read the evidence. It does not pass, and it says nothing about the work.

### Improvement rounds

A round reads the factory's past tasks, with what reviewers and authors said to each
other there and on the pull requests. For each result that was not acceptable it
works out why the factory made it that way. It acts on a proven cause, also from a single
task, on your corrections, and on a likely cause seen in two tasks. It makes the one
change that best keeps the problem away, a repair or a check before more instructions,
tries it on the case it comes from, and compares the
current and the changed factory on the same test tasks. Review adopts a change
only when it meets the rule in `workers/review/worker.md`. A repair of a proven cause that
makes nothing worse, but that no test task shows a gain for, is proposed to you. Review also sends anything that
touches the tests, the scorers, review, merging, the gates, the script, secrets or the improve
worker to you.

A round needs two things that the specification does not define: read access to
the factory's past tasks, and a comparison of two factory versions. The `improve`
and `review` workers ask for them with the extension fields `x-past-tasks` and
`x-comparisons`. A round in a runtime without them ends at once and says so.

Test tasks are Open Factory Spec benchmark suites in two private repositories,
one visible and one hidden. `GITHUB_TOKEN` must reach neither.

## Runtimes

The files follow the Open Factory Spec 0.1. What differs is how much of it each
runtime can carry out:

| | [SuperQode](https://github.com/SuperagenticAI/superqode) with SuperQode Web | [ofr](https://github.com/vishnumg/open-factory-runtime) |
| --- | --- | --- |
| Loads and validates | Yes | Yes |
| Runs Claude Code workers in containers, with secrets | Yes. SuperQode 2.50.1 without SuperQode Web refuses: its own workers have no shell, network or secrets | Yes |
| A message after `handoff` | Starts a new task | Goes to the stage it concerns |
| Hears when you merge a pull request (`follow_pull_request`) | No | Yes |
| Past tasks and comparison, for rounds | Yes | Yes |

```sh
python -m superqode.ofs validate software
ofr validate software
```

## Usage with SuperQode Web

Requirements: Linux, Docker, and the native version of Claude Code
(`claude install`).

1. Open **Factory Studio > All Studio Tools > Open Factory Spec** and add
   `vishnumg/open-industries/software` from GitHub. Each task then uses the newest
   version.
2. Give it a `GITHUB_TOKEN` that can write contents and pull requests in your
   projects, and a token from `claude setup-token` or an Anthropic API key.
3. Name a repository, say what you want, and start the task. Gates are answered
   on the same page.

For a new project, create the repository on GitHub first.

For improvement rounds, choose the folders with the visible and hidden test tasks
and a spending limit there. **Start now** runs a round. The Monday schedule has a
switch, which is off until you turn it on.

## Usage with ofr

Requirements: an installed `ofr` and `ofrd`, Docker, and the `claude` binary. See
the [ofr README](https://github.com/vishnumg/open-factory-runtime#requirements).
`ofrd` needs `GITHUB_TOKEN` (clones, pushes and pull requests) and Claude
credentials (`CLAUDE_CODE_OAUTH_TOKEN` or `ANTHROPIC_API_KEY`).

```sh
ofr validate software
ofr factory add software
```

### Projects

The factory lists no projects, only its own repository for improvement rounds.
Each task names its project's repository at
launch, and only that one is checked out. Any GitHub repository `GITHUB_TOKEN`
can reach will do; for a new project, create the repository first:

```sh
gh repo create vishnumg/my-project --private
```

### Run work

Name the project with `--repo` on every task (in the control centre, the New
task page's Repositories field):

```sh
# Start a new project: triage routes it to plan, and you approve the plan
ofr run --factory software --repo vishnumg/air-strings "Build AirStrings: ..."

# Change a project
ofr run --factory software --repo vishnumg/air-strings "Add a mute button"

# Ask a question; nothing changes
ofr run --factory software --worker triage --repo vishnumg/air-strings "How is pitch computed?"
```

### Answer a gate

Answer a gate in the terminal, in the control centre, or with
`ofr answer TASK "approved"` (or `"changes: ..."`).

Runs have open internet access: `factory.yaml` sets no `networkPolicy`, so
workers can read documentation, and projects can load packages, CDNs and model
files from any host.

The runner image is several gigabytes, so the first run pulls it for a while;
later runs use Docker's cache.

## Credits

The planning, bug-fixing, verification and review practices adapt ideas from
[pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan
(MIT licence). The `translate-intent` skill follows the "prompt translator"
xQc built on stream after Lauren Tan's advice on precise vocabulary: restate
the request in precise terms and explain each one before building.
