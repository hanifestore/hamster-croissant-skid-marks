#!/usr/bin/env python3
"""The Skid Marks Say He Is Winning.

One wordless picture: a tiny golden hamster sled-pulls an enormous
bakery croissant across a sunlit kitchen counter. He faces away from
the prize, leaning into a taut red-and-white baker's twine tied around
the croissant's tip, eyes squeezed shut, cheeks puffed, one sweat bead
flying. Behind the croissant, a flour skid trail and scattered crumbs
run back to a small empty plate: the physical evidence of how far he
has already hauled it. No words anywhere; the strain, the scale and
the skid marks carry the joke.

The picture ships beside this program as entry.jpg (1024x1024 JPEG).
This program validates it against the gate -- whole JPEG, exactly
1024x1024, at most 512 KiB, pinned by sha256 -- and writes it
unchanged to /output/entry.png. Standard library only, no network,
fully deterministic: two runs write byte-identical files.
"""

import hashlib
import os
import struct
import sys

MAX_BYTES = 512 * 1024
WIDTH = 1024
HEIGHT = 1024
# The gate caps the picture at 1024x1024 and 1 MiB; this entry holds
# itself to the stricter house limits used for every picture entry:
# long side at most 1440, short side at least 800, at most 512 KiB.
MAX_LONG_SIDE = 1440
MIN_SHORT_SIDE = 800
EXPECTED_SHA256 = "3f07bc1cac098c0dc6ae739e70d42a93e46e5dea082ec1a4d4bd8af5d5d943e9"
SOURCE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.jpg")
OUTPUT_PATH = "/output/entry.png"


def jpeg_dimensions(data):
    """Return (width, height) from the JPEG start-of-frame segment."""
    if data[:2] != b"\xff\xd8":
        raise ValueError("not a JPEG: missing start-of-image marker")
    pos = 2
    while pos + 4 <= len(data):
        if data[pos] != 0xFF:
            raise ValueError("corrupt JPEG segment marker")
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[pos + 5 : pos + 9])
            return width, height
        if marker == 0xD9 or marker == 0xDA:
            break
        length = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        pos += 2 + length
    raise ValueError("no start-of-frame segment found")


def main():
    with open(SOURCE_PATH, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.jpg is {len(data)} bytes, gate is {MAX_BYTES}")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("not a whole JPEG: missing end-of-image marker")
    width, height = jpeg_dimensions(data)
    if (width, height) != (WIDTH, HEIGHT):
        raise ValueError(f"expected {WIDTH}x{HEIGHT}, got {width}x{height}")
    if max(width, height) > MAX_LONG_SIDE or min(width, height) < MIN_SHORT_SIDE:
        raise ValueError(
            f"{width}x{height} breaks long<={MAX_LONG_SIDE} / short>={MIN_SHORT_SIDE}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"entry.jpg sha256 {digest} does not match the pinned picture")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)
    print(f"wrote {OUTPUT_PATH} ({len(data)} bytes, {width}x{height} JPEG)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
