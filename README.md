# ofr-dev

`ofr-dev` is the [Open Factory Spec](https://github.com/warpdotdev/open-factory-spec)
0.1 factory that develops
[Open Factory Runtime](https://github.com/vishnumg/open-factory-runtime) (`ofr`).
It takes requests through to reviewed pull requests, and runs on ofr itself, which
makes ofr its own first user. It was created with `ofr init`.

This repository also holds [`software`](software/), a general factory for
projects of any kind.

## Structure

| Path | Contents |
| --- | --- |
| `factory.yaml` | Repositories, secrets, the Slack integration, defaults for every worker, and the blueprint |
| `automations/slack-mention/automation.md` | Starts a task when someone mentions the bot in `#open-factory` |
| `automations/ci-alert/automation.md` | Triages a CI failure posted to the `ci-alerts` webhook |
| `automations/nightly-health/automation.md` | Every day at 03:30 UTC, reports stale pull requests and new TODOs |
| `webhooks/ci-alerts.yaml` | The CI webhook, authenticated by a token in its URL (`CI_ALERTS_WEBHOOK_TOKEN`) |
| `scorers/<name>/scorer.md` | Judges of implement runs, triage stages and whole tasks |
| `benchmarks/triage-smoke/` | Questions about ofr with known answers, to compare triage models |
| `workers/<name>/worker.md` | One worker each: settings in the front matter, its prompt in the body |
| `stages/<name>.md` | Prompts for the blueprint's stages |
| `runners/rust.yaml` | The sandbox workers run in: Debian with stable Rust, git and `gh` |

## Workflow

The foreman drives the blueprint:

```text
start → triage → implement → review → handoff → end
           │          ▲           │
           │          └─ changes ─┘
           └──── question or unclear ────► handoff
```

| Stage | Worker | Purpose |
| --- | --- | --- |
| `triage` | `triage` | Determines what is being asked, which repositories are involved, and whether it is a code change. Questions and unclear requests go straight to `handoff` |
| `implement` | `implement` | Makes the change on a branch and opens a pull request |
| `review` | `review` | Reviews the pull request. Its `approval` gate asks a person to approve the change or ask for changes, which return it to `implement` |
| `handoff` | `foreman` | Reports the result where the request came from, with links to any pull requests |

## Usage

Requirements: an installed `ofr` and `ofrd`, Docker, and the `claude` binary. See
the [ofr README](https://github.com/vishnumg/open-factory-runtime#requirements).

`ofrd` reads secret values from its own environment, then from Infisical when
`ofrd.toml` has `[secrets.infisical]`. It needs these:

| Secret | Purpose |
| --- | --- |
| `GITHUB_TOKEN` | Cloning the repositories, and pushing and opening pull requests from workers |
| `CLAUDE_CODE_OAUTH_TOKEN` or `ANTHROPIC_API_KEY` | Claude credentials for the workers |
| `CI_ALERTS_WEBHOOK_TOKEN` | The last path segment of the `ci-alerts` webhook URL |
A mention of the bot in `#open-factory` starts a task that talks in the message's
thread. The Slack app is `ofrd`'s, one for every factory, so its secrets are set
for `ofrd`, not declared here (see ofr's
[Slack guide](https://github.com/vishnumg/open-factory-runtime/blob/main/docs/slack.md)).
Slack needs `ofrd`'s ingress listener reachable at a public URL.

```sh
ofr validate .                   # check the factory against the spec
ofr config . implement           # show the settings the implement worker runs with
ofr run "Add a --version flag"   # run a request through the blueprint
ofr run --worker triage "What does ofr still need for §5.4 automations?"
```

Every run reaches only GitHub, Anthropic and ofrd, plus the Debian and Rust
hosts in `factory.yaml`'s `networkPolicy`. A blocked host shows up in the task's
activity as `egress blocked`.

```sh
ofr automation fire ci-alert --payload failure.json   # fire the CI automation by hand
ofr benchmark run triage-smoke                          # compare triage on opus and haiku
ofr scores --failing                                    # verdicts below a scorer's passing score
```

When a task reaches the review gate, answer it in the terminal or with
`ofr answer TASK "approved"`.
