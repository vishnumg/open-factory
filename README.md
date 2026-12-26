# Open Industries

Factories that turn a request into finished work. Each one is a folder with its
own workers, stages and rules, written in the
[Open Factory Spec](https://github.com/warpdotdev/open-factory-spec).

| Factory | What it makes |
| --- | --- |
| [`software`](software/) | Software projects of any kind, from requests to merged pull requests. It also improves itself |
| [`coloring-book`](coloring-book/) | A coloring book from a theme, as a PDF to print. It also improves itself |
| [`ofr-dev`](ofr-dev/) | Changes to [Open Factory Runtime](https://github.com/vishnumg/open-factory-runtime) (`ofr`), from requests to reviewed pull requests |

Every factory improves itself: once a week it can look at how its own work went, change
one thing, and keep the change if test tasks show that it is better. A proven repair that
they do not show is proposed to the owner. `ofr-dev` came
before this rule and does not follow it yet.

Each factory's README says how it works and how to run it.

## Adding a factory

Give it a folder of its own at the top of this repository:

| Path | Contents |
| --- | --- |
| `factory.yaml` | Name, repositories, secrets, defaults for every worker, and the blueprint |
| `workers/<name>/worker.md` | One worker each: settings in the front matter, its prompt in the body |
| `stages/<name>.md` | Prompts for the blueprint's stages |
| `README.md` | What it makes, how work moves through it, and how to run it |

It also needs these for its improvement rounds. Copy them from
[`coloring-book`](coloring-book/), the smallest factory, and put the new factory's name
and folder in them:

| Path | Contents |
| --- | --- |
| `automations/weekly-improvement/automation.md` | When a round starts |
| `stages/improve.md` and `workers/improve/worker.md` | How a round works, what it may read, and what it may change |
| `workers/review/worker.md` | Someone other than the maker who judges the work itself, and "The rule for a better factory" |
| `scorers/task-outcome/scorer.md` | A judge who grades every finished task, so that a round sees which ones fell short |
| In `factory.yaml` | The `improve` stage, which leads to the review, and this repository as a deferred one |

Judge the product and not what the maker says about it: open the page, run the program.
Without that, a round has nothing to measure. Then write test tasks for it, in places
apart from this public repository.

`skills/` and `runners/` are optional. A factory uses only the files in its own folder,
so one factory can change without affecting the others. Add it to the table above, and check every factory with:

```sh
pip install superqode==2.50.1
python check.py
```

The same check runs on every pull request, with the tests of the factories' scripts
(`python -m pytest tests`).
