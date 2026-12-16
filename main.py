"""Snowman on his first beach job: shade rentals, day one, SPF 5000.

Writes the finished 1024x1024 picture to the output directory.
The picture is a composite of two freely licensed Wikimedia Commons
photos, disclosed in the README. Image generation was blocked for
this entry, so no generated imagery is used.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    if size == 0:
        raise SystemExit("entry.png is empty")
    if size > 1048576:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    with open(target, "rb") as fh:
        header = fh.read(24)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, gate is 1024x1024")
    print(f"wrote {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
