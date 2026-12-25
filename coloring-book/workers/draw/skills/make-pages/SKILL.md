---
name: make-pages
description: Get pictures from the image model and build book.pdf from them, with exact page sizes and color only where it belongs. Use for every coloring book page.
---
# Make pages

Two scripts are next to this file. Install what they need once:

```sh
python3 -m venv /tmp/pages-env && /tmp/pages-env/bin/pip install -q -r requirements.txt
```

## 1. Pictures

```sh
/tmp/pages-env/bin/python picture.py /tmp/try/page-1.png --style lines --ratio 2:3 \
  "A fishing boat in a storm, seen from the side, with two fishermen pulling a net ..."
```

This asks Recraft V4.1 Flash V2, through OpenRouter, for three pictures and writes
`page-1-1.png` to `page-1-3.png`. A picture costs under one US cent, so choose the best of
several. The script adds what every page needs: clean outlines, white background, no gray,
no text. You write what the page shows:

- The subject and what it does, what is around it, the point of view, and how much detail.
  Name the parts that make it recognizable, and count what must be counted.
- For a mandala or a pattern: its symmetry, its rings and what is in each, and how fine it is.
- Say the same few words about the drawing style on every page, so that the pages belong
  together, and change the scene or composition itself.

The model takes only text. It cannot change a picture, so to correct one, ask for a new one
with a better text. After about 12 pictures for one page, simplify the scene.

| Page | `--style` | `--ratio` |
| --- | --- | --- |
| Outlines, portrait | `lines` | `2:3` |
| Outlines, landscape | `lines` | `3:2` |
| Colored all over | `colors` | as above |
| `half` on a landscape page | `colors` | `3:2` |
| `sample` on a landscape page | `colors` | `2:3` |

The model does not calculate. Draw a pattern that must be exact, such as a tiling, with
code, and save it as a PNG of at least 1200 pixels on its short side. It then goes the same way.
Words go wrong too, so leave them out of the pictures.

## 2. The book

Copy the picture of each page that you choose to `<theme>/page-1.png` and so on, and write
`<theme>/book.json`:

```json
{"paper": "A4", "landscape": true, "pages": [{"picture": "page-1.png", "layout": "sample"}]}
```

| Layout | Page |
| --- | --- |
| `lines` | Outlines only |
| `colors` | Colored all over |
| `half` | One picture, its left half colored and its right half outlines |
| `sample` | The same picture twice: colored on the left half, outlines on the right half |

"Left half colored, right half to color" means `sample` for every subject, mandalas too: each
half shows the whole picture. Use `half` only when the request asks for one picture that is split
down the middle. `"colored": "right"` swaps the sides. `paper` is `A3`, `A4`, `A5`, `Letter` or `[width, height]` in millimetres.

```sh
/tmp/pages-env/bin/python book.py <theme>
```

It traces the outlines, so that they print sharp, and takes the uncolored half from the same
picture, so that both halves match. It writes `<theme>/book.pdf` and a picture of each page in
`/tmp/pages`, and prints the size of each page and how much of its halves is colored. It fails
when that is not what `book.json` asks for, or when there are black patches. Then choose or
ask for another picture. Never change the script or the numbers to make it pass.
