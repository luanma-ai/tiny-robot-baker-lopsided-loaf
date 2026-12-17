"""Tiny proud robot baker holding his gloriously lopsided sourdough loaf.

The picture is shipped as hero_loaf.png beside this file; the grader runs
`python3 -P -s /bot/main.py` with no network, so this program copies the
committed image to the output directory as entry.png.
"""
import os
import shutil


HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE_IMAGE = os.path.join(HERE, "hero_loaf.png")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    if not os.path.isfile(SOURCE_IMAGE):
        raise SystemExit("hero_loaf.png is missing beside main.py")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    destination = os.path.join(OUTPUT_DIR, "entry.png")
    shutil.copyfile(SOURCE_IMAGE, destination)
    print("wrote", destination, os.path.getsize(destination), "bytes")


if __name__ == "__main__":
    main()
