"""Assemble the README banner frames into a one-pass GIF."""

from pathlib import Path
import sys

from PIL import Image


directory = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".reference-cache/banner-frames")
paths = [directory / f"{frame:02}.png" for frame in range(32)]
frames = []
for path in paths:
    with Image.open(path) as image:
        frames.append(image.convert("RGB"))
frames[0].save(
    "assets/banner.gif",
    save_all=True,
    append_images=frames[1:],
    duration=90,
    optimize=True,
)
