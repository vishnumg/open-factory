# Open Industries

Factories that turn a request into finished work. Each one is a folder with its
own workers, stages and rules, written in the
[Open Factory Spec](https://github.com/warpdotdev/open-factory-spec).

| Factory | What it makes |
| --- | --- |
| [`software`](software/) | Software projects of any kind, from requests to merged pull requests. It also improves itself |
| [`coloring-book`](coloring-book/) | A short coloring book from a theme, as a PDF to print. A first, simple version |
| [`ofr-dev`](ofr-dev/) | Changes to [Open Factory Runtime](https://github.com/vishnumg/open-factory-runtime) (`ofr`), from requests to reviewed pull requests |

Each factory's README says how it works and how to run it.

## Adding a factory

Give it a folder of its own at the top of this repository:

| Path | Contents |
| --- | --- |
| `factory.yaml` | Name, repositories, secrets, defaults for every worker, and the blueprint |
| `workers/<name>/worker.md` | One worker each: settings in the front matter, its prompt in the body |
| `stages/<name>.md` | Prompts for the blueprint's stages |
| `README.md` | What it makes, how work moves through it, and how to run it |

`skills/`, `scorers/`, `automations/` and `runners/` are optional. A factory uses
only the files in its own folder, so one factory can change without affecting the
others. Add it to the table above, and check it with:

```sh
python -m superqode.ofs validate <folder>
```
