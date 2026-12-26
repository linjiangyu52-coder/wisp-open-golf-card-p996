#!/usr/bin/env python3
"""Write xmiaano's Wisp Open golf card to /output/entry.png.

The card is a clubhouse chalkboard: the golfer's name, all ten holes
of the round with the byte count of each Wisp program beside its par,
and the total (2,973 bytes, 567 under the 3,540 par). draw_card.py in
this repository renders entry.png; this entrypoint checks the shipped
image against the gate (a whole PNG, 1024 by 1024, at most 1 MiB) and
copies it to the harness output path.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
TARGET = "/output/entry.png"
MAX_BYTES = 1_048_576
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_png(path):
    """Return (width, height, size); raise ValueError if not gate-clean."""
    with open(path, "rb") as handle:
        head = handle.read(24)
    size = os.path.getsize(path)
    if len(head) < 24 or not head.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} is not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"card is {width}x{height}, the gate wants 1024x1024")
    if size > MAX_BYTES:
        raise ValueError(f"card is {size} bytes, over the 1 MiB gate")
    return width, height, size


def main():
    try:
        width, height, size = check_png(SOURCE)
    except (OSError, ValueError) as error:
        print(f"entry card rejected: {error}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)
    print(f"wrote {TARGET}: {width}x{height} PNG, {size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
