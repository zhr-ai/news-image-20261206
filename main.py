#!/usr/bin/env python3
"""News-image entry for make.fun: Sum up 6 December's world news in one image.

The image is the entry.png beside this file: a newspaper front page
summarising the world news of Sunday 6 December 2026 (Fort Hood firing
squad, Fujian tunnel fire, Pakistan mine attack, China's satellite
missile-intercept test, Nvidia's delayed 10-Q, TSMC's fifth Arizona fab,
plus a footer strip). The program copies it to /output/entry.png
(or $MAKEFUN_OUTPUT_DIR/entry.png outside the grader's container).

Standard library only, no network, deterministic: running it twice
writes identical bytes.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def picture_size(path):
    """(width, height) of a PNG from its IHDR, or None if not a PNG."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)

    # Verify the copy landed byte-for-byte: a partial or corrupted
    # write must fail loudly instead of silently shipping a bad image.
    with open(src, "rb") as f:
        src_bytes = f.read()
    with open(dst, "rb") as f:
        dst_bytes = f.read()
    copy_ok = src_bytes == dst_bytes

    size = os.path.getsize(src)
    dims = picture_size(src)
    problems = []
    if not copy_ok:
        problems.append("copy check: entry.png at the destination does "
                        "not match the source byte-for-byte")
    if size > MAX_BYTES:
        problems.append(
            f"picture cap: entry.png is {size:,} bytes (max {MAX_BYTES:,})"
        )
    if dims is None:
        problems.append(
            "picture: entry.png is neither a PNG nor a JPEG whose size "
            "can be read (by its first bytes, whatever its name says)"
        )
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        problems.append(
            f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
        )
    if problems:
        facts = f"{size:,} bytes"
        if dims:
            facts += f", {dims[0]}x{dims[1]} pixels"
        word = "reasons" if len(problems) != 1 else "reason"
        print(
            f"main.py: copied entry.png ({facts}), but the gate refuses "
            f"it ({len(problems)} {word}):",
            file=sys.stderr,
        )
        for line in problems:
            print(f"  {line}", file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    raise SystemExit(main())
