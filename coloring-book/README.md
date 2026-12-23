# coloring-book

A small [Open Factory Spec](https://github.com/warpdotdev/open-factory-spec) 0.1
factory that turns a theme into a coloring book, as a PDF to print. It is a first,
simple version: no cover, no review and no publishing.

```text
start → draw → handoff → end
```

| Stage | Worker | Purpose |
| --- | --- | --- |
| `draw` | `draw` | Draws the pages, builds the PDF and opens a pull request |
| `handoff` | `foreman` | Replies with the link and what is on each page |

A book is 5 A4 pages unless the request says otherwise. The pull request holds
`<theme>/book.pdf` and an SVG file for each page. A person merges it.

## Usage with SuperQode Web

1. Create a GitHub repository for the books, with at least a README in it.
2. Open **Factory Studio > All Studio Tools > Open Factory Spec** and add
   `vishnumg/open-industries/coloring-book` from GitHub.
3. Give it a `GITHUB_TOKEN` that can write contents and pull requests in that
   repository, and a token from `claude setup-token` or an Anthropic API key.
4. Name the repository, write a theme such as "sea animals", and start the task.
