"""Builds book.pdf from pictures, with exact page sizes and color only where it belongs.

Usage: python book.py FOLDER

FOLDER/book.json says how, for example:

    {"paper": "A4", "landscape": true, "pages": [
        {"picture": "page-1.png", "layout": "sample"}]}

Layouts:
    lines   outlines only
    colors  colored all over
    half    one picture, colored on the left half and outlines on the right half
    sample  the picture twice: colored on the left half, outlines on the right half

"colored": "right" on a page swaps the sides of half and sample. "paper" is A3, A4, A5,
Letter or [width, height] in millimetres, in portrait. "white" on a page says what is white
in its colored picture on purpose, such as "the skirt is white cloth".

The outlines are traced, so they print sharp at any size, whatever the size of the picture.
"""

import io
import json
import sys
from pathlib import Path

import numpy
import pymupdf
import vtracer
from PIL import Image
from scipy import ndimage

PAPERS = {"A3": (297, 420), "A4": (210, 297), "A5": (148, 210), "Letter": (216, 279)}
LAYOUTS = ("lines", "colors", "half", "sample")
POINTS = 72 / 25.4
MARGIN = 10
# The long side of a larger picture, such as one drawn with code, is brought down to this.
LARGEST = 1600
GAP = 10
# How much larger than the picture its outlines are traced.
SCALE = 4
# A line is thinner than this many millimetres. What is thicker prints as a black patch.
THICK = 2.5
# A line is this much darker than the lightest place near it, however faint or colored it is.
DARKER = 0.8
# The paler parts of a line are only this much darker. They count where they join a line.
PALER = 0.93
# How far "near" reaches, in pixels of the picture.
NEAR = 9
# More white than this, in percent of a colored picture, is a part that was left uncolored.
WHITE = 20


def outlines(picture: Image.Image, colored: bool) -> numpy.ndarray:
    """Where the lines are, in a larger copy of the picture."""
    size = (picture.width * SCALE, picture.height * SCALE)
    # The strongest channel is low only in black. A deep blue or red has a high one.
    large = numpy.asarray(picture.resize(size, Image.Resampling.LANCZOS)).max(axis=2)
    small = numpy.asarray(picture).max(axis=2)
    # One limit for the whole picture breaks thin lines into dashes and loses fine patterns,
    # because their gray and brown lines pass above it. So compare with what is around them.
    lightest, darkest = (
        numpy.asarray(Image.fromarray(near).resize(size, Image.Resampling.BILINEAR)).astype(int)
        for near in (
            ndimage.grey_closing(small, size=(NEAR, NEAR)),
            ndimage.minimum_filter(small, size=3),
        )
    )
    # Halfway between the two is the edge of a line, so it stays as thin as it was drawn.
    inside = large < (lightest + darkest) // 2
    dark = large < (100 if colored else 140)
    lines = inside & (large < lightest * DARKER) | dark
    found, count = ndimage.label(lines, numpy.ones((3, 3)))
    sizes = numpy.bincount(found.ravel(), minlength=count + 1)
    specks = sizes < (2 * SCALE) ** 2
    specks[0] = False
    lines &= ~specks[found]
    # A pale line wavers around any limit. Following it from its darker parts keeps it whole.
    pale = inside & (large < lightest * PALER)
    return ndimage.binary_propagation(lines, numpy.ones((3, 3)), mask=lines | pale)


def drawn(lines: numpy.ndarray) -> pymupdf.Document:
    """The outlines as curves, on a page of the size of the array."""
    height, width = lines.shape
    pixels = numpy.full((height, width, 4), 255, "uint8")
    pixels[lines, :3] = 0
    tracer = vtracer.Config.bw()
    tracer.filter_speckle = SCALE
    svg = tracer.convert_pixels(pixels.tobytes(), width, height)
    made = pymupdf.open("pdf", pymupdf.open("svg", svg.encode()).convert_to_pdf())
    assert tuple(round(side) for side in made[0].rect.br) == (width, height)
    return made


def fills(picture: Image.Image, lines: numpy.ndarray) -> Image.Image:
    """The colors without the lines, which reach below the middle of each line."""
    size = (picture.width * SCALE // 2, picture.height * SCALE // 2)
    colors = numpy.array(picture.resize(size, Image.Resampling.LANCZOS))
    # A background that is nearly white would show as a pale box on the page.
    colors[colors.min(axis=2) > 235] = 255
    lines = lines[::2, ::2]
    # The soft edge of a line has its color mixed in. Take the nearest clean color of the same
    # area there, or the average of the area where it is too narrow for that.
    edges = ndimage.binary_dilation(lines, iterations=SCALE) & ~lines
    clean = ~(lines | edges)
    if clean.any():
        areas, count = ndimage.label(~lines)
        nearest = tuple(nearest_true(clean))
        same = edges & (areas[nearest] == areas)
        colors[same] = colors[nearest][same]
        other = edges & ~same
        numbers = numpy.arange(count + 1)
        averages = [ndimage.mean(colors[..., part], areas, numbers) for part in range(3)]
        colors[other] = numpy.stack(averages, axis=1)[areas[other]].astype("uint8")
    if not lines.all():
        colors = colors[tuple(nearest_true(~lines))]
    return Image.fromarray(colors)


def nearest_true(where: numpy.ndarray) -> numpy.ndarray:
    """For each place, the indices of the nearest one that is true."""
    return ndimage.distance_transform_edt(~where, return_distances=False, return_indices=True)


def trimmed(picture: Image.Image) -> Image.Image:
    """The picture without its white edges, so that it fills the page."""
    inked = numpy.asarray(picture).min(axis=2) < 200
    if not inked.any():
        sys.exit("A picture is empty.")
    rows, columns = numpy.flatnonzero(inked.any(axis=1)), numpy.flatnonzero(inked.any(axis=0))
    box = columns[0] - 4, rows[0] - 4, columns[-1] + 5, rows[-1] + 5
    page = Image.new("RGB", (int(box[2] - box[0]), int(box[3] - box[1])), "white")
    page.paste(picture, (int(-box[0]), int(-box[1])))
    return page


def fit(box: pymupdf.Rect, width: int, height: int) -> pymupdf.Rect:
    scale = min(box.width / width, box.height / height)
    x, y = (box.x0 + box.x1) / 2, (box.y0 + box.y1) / 2
    w, h = width * scale / 2, height * scale / 2
    return pymupdf.Rect(x - w, y - h, x + w, y + h)


def add_page(
    book: pymupdf.Document, folder: Path, about: dict, paper: tuple
) -> tuple[float, float]:
    """Returns how much of the page is black patches, in square millimetres, and how much of a
    colored picture is white, in percent of the picture without its lines."""
    layout, side = about["layout"], about.get("colored", "left")
    if layout not in LAYOUTS or side not in ("left", "right"):
        sys.exit(f"Unknown layout: {about}")
    picture = trimmed(Image.open(folder / about["picture"]).convert("RGB"))
    picture.thumbnail((LARGEST, LARGEST), Image.Resampling.LANCZOS)
    lines = outlines(picture, layout != "lines")
    curves = drawn(lines)
    width, height = (side_ * POINTS for side_ in paper)
    page = book.new_page(width=width, height=height)
    edge, middle = MARGIN * POINTS, width / 2
    whole = pymupdf.Rect(edge, edge, width - edge, height - edge)
    if layout == "sample":
        gap = GAP / 2 * POINTS
        boxes = {
            "left": pymupdf.Rect(edge, edge, middle - gap, height - edge),
            "right": pymupdf.Rect(middle + gap, edge, width - edge, height - edge),
        }
    else:
        boxes = {side: whole}
    places = {name: fit(box, *picture.size) for name, box in boxes.items()}

    white = 0.0
    if layout != "lines":
        colors, place = fills(picture, lines), places[side]
        if layout == "half":
            half = colors.width // 2
            start = 0 if side == "left" else half
            colors = colors.crop((start, 0, start + half, colors.height))
            place = pymupdf.Rect(place)
            if side == "left":
                place.x1 = middle
            else:
                place.x0 = middle
        white = 100 * float((numpy.asarray(colors).min(axis=2) > 235).mean())
        data = io.BytesIO()
        colors.save(data, "PNG")
        page.insert_image(place, stream=data.getvalue(), keep_proportion=False)
    for place in places.values():
        page.show_pdf_page(place, curves, 0)

    one = next(iter(places.values())).width / POINTS / lines.shape[1]
    reach = max(1, round(THICK / 2 / one))
    padded = numpy.pad(lines, 1)
    thick = ndimage.distance_transform_edt(padded) > reach
    return float(thick.sum() * one * one), white


def coloring(page: pymupdf.Page) -> tuple[float, float]:
    """How much of the left and the right half of a finished page has color, in percent."""
    seen = page.get_pixmap(dpi=50, alpha=False)
    pixels = numpy.frombuffer(seen.samples, "uint8").reshape(seen.height, seen.width, 3)
    colored = numpy.ptp(pixels.astype(int), axis=2) > 40
    middle = seen.width // 2
    return tuple(
        round(100 * float(half.mean()), 1)
        for half in (colored[:, : middle - 1], colored[:, middle + 1 :])
    )


def main() -> None:
    folder = Path(sys.argv[1])
    about = json.loads((folder / "book.json").read_text())
    paper = about.get("paper", "A4")
    paper = tuple(PAPERS[paper] if isinstance(paper, str) else paper)
    if about.get("landscape"):
        paper = (max(paper), min(paper))
    book = pymupdf.open()
    measures = [add_page(book, folder, page, paper) for page in about["pages"]]
    book.save(folder / "book.pdf", garbage=4, deflate=True)

    wrong = False
    for page, asked, (patch, white) in zip(
        pymupdf.open(folder / "book.pdf"), about["pages"], measures, strict=True
    ):
        size = [round(length / POINTS) for length in page.rect.br]
        left, right = coloring(page)
        problems = []
        if size != [round(length) for length in paper]:
            problems.append("wrong size")
        layout, side = asked["layout"], asked.get("colored", "left")
        with_color = {"lines": "", "colors": "left right"}.get(layout, side)
        for name, share in (("left", left), ("right", right)):
            if name in with_color and share < 5:
                problems.append(f"no color on the {name}")
            if name not in with_color and share > 0.5:
                problems.append(f"color on the {name}")
        if patch > 20:
            problems.append(f"black patches of {patch:.0f} square mm")
        if white > WHITE and not asked.get("white"):
            problems.append("parts left uncolored")
        page.get_pixmap(dpi=100).save(f"/tmp/pages/{page.number + 1}.png")
        print(
            f"page {page.number + 1}: {size[0]} x {size[1]} mm,",
            f"{white:.0f}% of the colored picture is white," if with_color else "no color,",
            "; ".join(problems) or "OK",
        )
        wrong = wrong or bool(problems)
    sys.exit(int(wrong))


if __name__ == "__main__":
    Path("/tmp/pages").mkdir(exist_ok=True)
    main()
