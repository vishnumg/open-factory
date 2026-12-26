"""Asks the image model for pictures of one page.

Usage: python picture.py OUT.png --page 1 --style lines|colors [--ratio 2:3] [--count 3]
       "What the page shows"

Writes OUT-1.png, OUT-2.png and so on. Needs OPENROUTER_API_KEY.

A page gets at most 12 pictures of one scene. What the model has got wrong 12 times it gets
wrong again, so the script then wants another scene, asked for with --new-scene.
"""

import argparse
import base64
import io
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from PIL import Image

MODEL = "recraft/recraft-v4.1-flash-v2"
ADDRESS = os.environ.get("OPENROUTER_URL", "https://openrouter.ai/api/v1")
RATIOS = ("1:1", "2:1", "1:2", "3:2", "2:3", "4:3", "3:4", "5:4", "4:5", "16:9", "9:16")
# Pictures of one scene, over all rounds of review, and where they are counted.
MOST = 12
COUNTED = Path("/tmp/pictures.json")
COMMON = (
    "Clean, closed, even, solid black outlines. No dashed lines. No large black areas, no "
    "gray, no shading, no hatching, no frame, no text, no signature. The whole picture is "
    "inside the image, with nothing cut off."
)
STYLES = {
    "lines": "Black and white line art for a coloring book page, uncolored, on a pure white "
    "background. " + COMMON,
    # Its outlines become the page to color, so they have to be there.
    "colors": "Coloring book page that is fully colored in, from edge to edge: every shape "
    "filled with one flat, vibrant color, and the sky, the ground, the water and the background "
    "too, with bold black outlines around every shape. Nothing is left uncolored. " + COMMON,
}


def ask(prompt: str, ratio: str, count: int) -> dict:
    wanted = {
        "model": MODEL,
        "prompt": prompt,
        "aspect_ratio": ratio,
        "n": count,
        "response_format": "b64_json",
    }
    headers = {
        "Authorization": f"Bearer {os.environ['OPENROUTER_API_KEY']}",
        "Content-Type": "application/json",
    }
    request = urllib.request.Request(f"{ADDRESS}/images", json.dumps(wanted).encode(), headers)
    for wait in (5, 20, 60, None):
        try:
            with urllib.request.urlopen(request, timeout=300) as answer:
                return json.load(answer)
        except urllib.error.HTTPError as error:
            text = error.read().decode(errors="replace")[:500]
            if wait is None or error.code not in (429, 500, 502, 503):
                sys.exit(f"OpenRouter refused the picture ({error.code}): {text}")
        except urllib.error.URLError as error:
            if wait is None:
                sys.exit(f"OpenRouter did not answer: {error.reason}")
        time.sleep(wait)
    raise AssertionError


def count(page: int, more: int, new_scene: bool) -> None:
    """Stops when the page has had enough pictures of the same scene."""
    counted = json.loads(COUNTED.read_text()) if COUNTED.is_file() else {}
    had = 0 if new_scene else counted.get(str(page), 0)
    if had + more > MOST:
        sys.exit(
            f"Page {page} has had {had} pictures of this scene, and {MOST} is the most. Choose "
            "one of them, or show something the model can draw and pass --new-scene: another "
            "subject, or this one from where the part that goes wrong is not in view."
        )
    COUNTED.write_text(json.dumps(counted | {str(page): had + more}))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    parser.add_argument("prompt")
    parser.add_argument("--page", type=int, required=True)
    parser.add_argument("--new-scene", action="store_true")
    parser.add_argument("--style", choices=STYLES, required=True)
    parser.add_argument("--ratio", choices=RATIOS, default="2:3")
    parser.add_argument("--count", type=int, choices=range(1, 7), default=3)
    given = parser.parse_args()
    if not os.environ.get("OPENROUTER_API_KEY"):
        sys.exit("OPENROUTER_API_KEY is missing.")
    count(given.page, given.count, given.new_scene)
    answer = ask(f"{given.prompt.strip()}\n\n{STYLES[given.style]}", given.ratio, given.count)
    given.out.parent.mkdir(parents=True, exist_ok=True)
    for number, picture in enumerate(answer["data"], 1):
        file = given.out.with_name(f"{given.out.stem}-{number}.png")
        image = Image.open(io.BytesIO(base64.b64decode(picture["b64_json"]))).convert("RGBA")
        page = Image.new("RGBA", image.size, "white")
        Image.alpha_composite(page, image).convert("RGB").save(file)
        print(file, *image.size)
    print("cost in USD:", (answer.get("usage") or {}).get("cost"))


if __name__ == "__main__":
    main()
