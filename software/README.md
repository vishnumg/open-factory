# software

`software` is a general [Open Factory Spec](https://github.com/warpdotdev/open-factory-spec)
0.1 factory. It builds and changes software projects of any kind (web apps,
CLIs, libraries, services), from requests to reviewed pull requests, and runs
on [ofr](https://github.com/vishnumg/open-factory-runtime).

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
| `skills/<name>/SKILL.md` | Knowledge shared by every worker: translating a request into precise terms, starting a project, fixing a bug, proving a change works, verifying a web app or a CLI, writing `CLAUDE.md` |
| `runners/general.yaml` | The sandbox: the Dev Containers universal image (Node.js, Python, Go, Java, .NET, Ruby, PHP, C++, git, `gh`) |
| `scorers/<name>/scorer.md` | Judges of whole tasks and of implement runs |

## Workflow

The foreman drives the blueprint:

```text
start → triage ─┬─ small, clear change ─────────────────► implement → review → handoff → end
                ├─ new project or larger feature → plan ─┘     ▲          │
                │                         (plan-approval gate)  └─ changes ┘
                └─ question or unclear ──────────────────────────────────────► handoff
```

| Stage | Worker | Purpose |
| --- | --- | --- |
| `triage` | `triage` | Translates the request into the precise terms a senior engineer or designer would use, each explained in one line. Works out what is asked, the project's kind and stack, and how it checks itself. Picks the route |
| `plan` | `plan` | For new projects, larger features, and requests whose translation added assumptions: opens with the translated request for you to confirm, then the data shape, approach, stack, acceptance criteria, verification, files and first slice. Its `plan-approval` gate asks a person to approve the plan or ask for changes |
| `implement` | `implement` | Makes the change on a branch, runs the project's checks, checks it the way a user would, and opens a pull request |
| `review` | `review` | An agent that did not write the change runs it, tries to break it, and gives one verdict (see below) |
| `handoff` | `foreman` | Reports the result to the requester, with links and how to try the change |

### After handoff

A task you start by hand or from a Slack thread stays open after `handoff`. The
handoff reply ends with what is **Done**, what was **Not checked** and why, and
what **Remains** from the plan.

- **You merge the pull request.** ofr tells the foreman within about a minute. The
  foreman starts the next remaining slice by itself, from the updated default
  branch and in a new pull request. When nothing remains, it ends the task with a
  summary.
- **You write a message.** The foreman answers a question itself. A correction goes
  to `implement`, a change of plan to `plan`, and a new request to `triage`. From
  there the work passes review and its gates like any other change.
- **You close a pull request without merging it.** Nothing happens; write a message
  to say what you want instead.

To stop, say so in a message, or run `ofr end TASK`. The foreman has no GitHub
token, so only the stage workers can push and open pull requests.

This needs an ofr whose foreman has the `follow_pull_request` tool.

## Usage

Requirements: an installed `ofr` and `ofrd`, Docker, and the `claude` binary. See
the [ofr README](https://github.com/vishnumg/open-factory-runtime#requirements).
`ofrd` needs `GITHUB_TOKEN` (clones, pushes and pull requests) and Claude
credentials (`CLAUDE_CODE_OAUTH_TOKEN` or `ANTHROPIC_API_KEY`).

```sh
ofr validate software
ofr factory add software
```

### Projects

The factory lists no projects. Each task names its project's repository at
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

### Review verdicts

The review worker's verdict decides whether a change needs you, following the
"never block on the human, but ask when in doubt" approach of
[pstack](https://github.com/cursor/plugins):

| Verdict | Next |
| --- | --- |
| `PASS`, `PASS+NOTES` | Straight to `handoff`; notes go to the requester |
| `FAIL`, `FAIL+NOTES` | Back to `implement` with the findings |
| `HUMAN` | The `approval` gate waits for you |

The reviewer answers `HUMAN` for irreversible actions (deploys, data deletion,
history rewrites, messages to people), anything touching security, privacy,
data, auth or billing, high-severity risk, and new or unclear cases. Merging
stays with you either way.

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
