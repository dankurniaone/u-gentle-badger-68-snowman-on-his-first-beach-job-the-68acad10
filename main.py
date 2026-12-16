"""Snowman on his first beach job: the day-one lifeguard.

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
    print(f"wrote {target} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
