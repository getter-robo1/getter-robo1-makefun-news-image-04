#!/usr/bin/env python3
"""Copy entry.png to the make.fun output directory.

Standard library only (os, shutil, sys): the grader provides no Pillow.
The image itself is shipped in the repository next to this file.
"""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png not found next to main.py", file=sys.stderr)
        sys.exit(1)
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # The two runs must write the same bytes: confirm the copy is whole.
    if os.path.getsize(dst) != os.path.getsize(src):
        print("copied entry.png has the wrong size", file=sys.stderr)
        sys.exit(1)
    print("wrote %s (%d bytes)" % (dst, os.path.getsize(dst)))


if __name__ == "__main__":
    main()
