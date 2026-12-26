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
/tmp/pages-env/bin/python picture.py /tmp/try/page-1.png --page 1 --style lines --ratio 2:3 \
  "A fishing boat in a storm, seen from the side, with two fishermen pulling a net ..."
```

This asks Recraft V4.1 Flash V2, through OpenRouter, for three pictures and writes
`page-1-1.png` to `page-1-3.png`. A picture costs under one US cent, so choose the best of
several. The script adds what every page needs: clean outlines, a white background or every
area colored, no gray, no text. Do not say it again or differently. You write what the page shows:

- The subject and what it does, what is around it, the point of view, and how much detail.
  Name the parts that make it recognizable, and count what must be counted.
- For a mandala or a pattern: its symmetry, its rings and what is in each, and how fine it is.
- Say the same few words about the drawing style on every page, so that the pages belong
  together, and change the scene or composition itself.

The model takes only text. It cannot change a picture, so to correct one, ask for a new one
with a better text. The script stops after 12 pictures of one scene, counted over all rounds of
review. What went wrong 12 times is something the model cannot draw, such as how a machine
works. Then show something else with `--new-scene`: another subject when the request does not
name this one, or this one from where that part is not in view.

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
`/tmp/pages`, and prints the size of each page and how much of its colored picture is white. It
fails when a page is not what `book.json` asks for, when it has black patches, or when more
than 20% of a colored picture is white. Then choose or ask for another picture. When the white is
right, such as a dancer's white skirt, name it on that page: `"white": "the skirt is white cloth"`.

Never change the script or the numbers to make it pass, and never put a script of your own
between a picture and the book. Cleaning a picture up breaks its lines and erases small things
such as faces.
