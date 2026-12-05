#!/usr/bin/env python3
"""Sum up 4 December 2026's world news in one image.

Deterministic, offline entry program for the make.fun bounty
"Sum up 4 December's world news in one image".

The artwork (entry.png, a 1024x1024 newspaper-front-page summary drawn
with PIL) is bundled in this repository. This program simply copies it
byte-for-byte to entry.png in MAKEFUN_OUTPUT_DIR (default /output), so
every run produces identical output. No network access, no randomness,
no third-party packages: Python 3.13 standard library only.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(src):
        print(f"error: bundled image not found: {src}", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)
    print(f"wrote {dst}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
