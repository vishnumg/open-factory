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
| `factory.yaml` | The projects (repositories), secrets, network policy, defaults for every worker, and the blueprint |
| `workers/<name>/worker.md` | One worker each: settings in the front matter, its prompt in the body |
| `stages/<name>.md` | Prompts for the blueprint's stages |
| `skills/<name>/SKILL.md` | Knowledge shared by every worker: starting a project, verifying a web app or a CLI, writing `CLAUDE.md` |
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
| `triage` | `triage` | Works out what is asked, the project's kind and stack, and how it checks itself. Picks the route |
| `plan` | `plan` | For new projects and larger features: the approach, stack, files, verification and first slice. Its `plan-approval` gate asks a person to approve the plan or ask for changes |
| `implement` | `implement` | Makes the change on a branch, runs the project's checks, checks it the way a user would, and opens a pull request |
| `review` | `review` | Reviews the pull request, including security. Its `approval` gate asks a person to approve the change or ask for changes, which return it to `implement` |
| `handoff` | `foreman` | Reports the result to the requester, with links and how to try the change |

## Usage

Requirements: an installed `ofr` and `ofrd`, Docker, and the `claude` binary. See
the [ofr README](https://github.com/vishnumg/open-factory-runtime#requirements).
`ofrd` needs `GITHUB_TOKEN` (clones, pushes and pull requests) and Claude
credentials (`CLAUDE_CODE_OAUTH_TOKEN` or `ANTHROPIC_API_KEY`).

```sh
ofr validate software
ofr factory add software
```

### Add a project

Every project is a deferred repository in `factory.yaml`, so only the one a task
names is checked out. To add one, create the repository if it is new, add it,
and reload the factory:

```sh
gh repo create vishnumg/my-project --private   # only for a new project
```

```yaml
repositories:
  - owner: vishnumg
    name: my-project
    deferred: true
```

```sh
ofr factory add software
```

### Run work

Name the project with `--repo` on every task:

```sh
# Start a new project: triage routes it to plan, and you approve the plan
ofr run --factory software --repo vishnumg/air-strings "Build AirStrings: ..."

# Change a project
ofr run --factory software --repo vishnumg/air-strings "Add a mute button"

# Ask a question; nothing changes
ofr run --factory software --worker triage --repo vishnumg/air-strings "How is pitch computed?"
```

Answer a gate in the terminal, in the control centre, or with
`ofr answer TASK "approved"` (or `"changes: ..."`).

Every run reaches only GitHub, Anthropic and ofrd, plus the package registries,
Ubuntu mirrors and Playwright hosts in `factory.yaml`'s `networkPolicy`. A
project that loads something else at run time, such as a model from a CDN,
needs its host added there; a blocked host shows up in the task's activity as
`egress blocked`.

The runner image is several gigabytes, so the first run pulls it for a while;
later runs use Docker's cache.
