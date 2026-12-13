# ofr-dev

The factory that develops [ofr](https://github.com/vishnumg/open-factory-runtime),
the Rust runtime for the [Open Factory Spec](https://github.com/warpdotdev/open-factory-spec)
0.1. ofr runs it, so ofr is its own first user. It started from `ofr init`.

| Path | What it is |
| --- | --- |
| `factory.yaml` | Repositories, defaults for every worker, and the blueprint |
| `workers/<name>/worker.md` | One worker each: settings above `---`, its prompt below |
| `stages/<name>.md` | Prompts for the blueprint's stages |
| `runners/rust.yaml` | The sandbox workers run in: Debian with stable Rust, git and `gh` |

The blueprint runs triage → implement → review → handoff. The review stage
has an approval gate where a person approves the change or asks for more.

## Running it

```sh
ofr validate .
ofr config . implement           # the settings the implement worker runs with
ofr run --worker triage "What does ofr still need for §5.4 automations?"
```

ofrd reads secret values from its own environment, so start it with
`GITHUB_TOKEN` and `ANTHROPIC_API_KEY` (or `CLAUDE_CODE_OAUTH_TOKEN`) set.
