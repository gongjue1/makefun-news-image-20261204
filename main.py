#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261204.

Copies the front page drawn for Friday 4 December 2026 (entry.png, in
this repository) to the grader's output directory, after checking it
against the competition gate: a whole PNG, at most 1 MiB, at most
1024 by 1024 pixels. Standard library only; no network; the same
bytes are written on every run.
"""

import hashlib
import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def png_size(path):
    """Return (width, height) from a PNG file, verifying its signature."""
    with open(path, "rb") as fh:
        head = fh.read(33)
        fh.seek(-12, os.SEEK_END)
        tail = fh.read(12)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    if tail[4:8] != b"IEND":
        raise ValueError("entry.png is truncated: no IEND chunk")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")

    size = os.path.getsize(src)
    if size > MAX_BYTES:
        raise ValueError(f"entry.png is {size} bytes, over the 1 MiB limit")
    width, height = png_size(src)
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError(f"entry.png is {width}x{height}, over 1024x1024")

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)

    digest = hashlib.sha256(open(dst, "rb").read()).hexdigest()
    print(f"wrote {dst} ({width}x{height}, {size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
