# coloring-book

An [Open Factory Spec](https://github.com/warpdotdev/open-factory-spec) 0.1 factory
that turns a theme into a coloring book, as a PDF to print. It looks at its own pages,
sends weak ones back, and improves itself.

```text
start → draw ⇄ review → handoff → end
improve → review → handoff
```

| Stage | Worker | Purpose |
| --- | --- | --- |
| `draw` | `draw` | Gets the pictures from an image model, builds the PDF and opens a pull request |
| `review` | `review` | Checks every part of the request, looks at every page, and sends the book back at most twice |
| `handoff` | `foreman` | Replies with the link and what is still missing, if anything |
| `improve` | `improve` | Once a week, tries one change to this factory and measures it |

The request decides what the book is. Where it says nothing, a book has 5 pages in A4
portrait, with black outlines on white. The pull request holds `<theme>/book.pdf`, the
picture of each page and `book.json`, which says how they become pages. A person merges it.

The pictures come from
[Recraft V4.1 Flash V2](https://openrouter.ai/recraft/recraft-v4.1-flash-v2) through
OpenRouter, at $0.007 each in December 2026. They are about 1,000 pixels wide, so a
[script](workers/draw/skills/make-pages/) traces their outlines to print sharp. It also sets
the exact page size, and colors one half of a page when that is asked for.

After every task, the [task outcome](scorers/task-outcome/scorer.md) scorer grades whether
each part of the request was met. It reads the transcripts and cannot see the pages, which
the review does. Its grade changes nothing about the book. Improvement rounds learn from it.

## Usage with SuperQode Web

1. Create a GitHub repository for the books, with at least a README in it.
2. Open **Factory Studio > All Studio Tools > Open Factory Spec** and add
   `vishnumg/open-industries/coloring-book` from GitHub.
3. Give it a `GITHUB_TOKEN` that can write contents and pull requests in that
   repository, an `OPENROUTER_API_KEY` from [OpenRouter](https://openrouter.ai/settings/keys)
   with some credit, and a token from `claude setup-token` or an Anthropic API key.
4. Name the repository, write a theme such as "sea animals", and start the task.

## Improvement rounds

A round looks for what went wrong, or what you corrected, in the tasks of the last 30 days,
and works out why the factory made it that way. It acts on a proven cause, also from a single
book, on your corrections, and on a likely cause seen in two books. It makes the one change
that best keeps the problem away, a repair or a check before more instructions, runs the old and the new factory on the same test
tasks, three times each, and opens a pull request here. The review worker applies the
rule in [its instructions](workers/review/worker.md) and closes a change that did not win.
You merge one that did. A repair of a proven cause that makes nothing worse, but that no test
task shows a gain for, stays open too: the review says so, and you decide.

What you write to the foreman counts as a correction, so say there what you did not like.

A round costs real money or usage, and starts only when you start it or switch on its
schedule. It needs, in SuperQode Web:

- The factory added from GitHub.
- Two folders with test tasks, one visible and one hidden from the factory, and a
  spending limit. **Save as a test task...** under a finished task adds one.
- A `GITHUB_TOKEN` that can also write contents and pull requests here, and that cannot
  reach the test tasks.
