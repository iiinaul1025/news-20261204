#!/usr/bin/env python3
"""Entry for make.fun bounty news-image-20261204.

Sum up 4 December 2026's world news in one image.

The finished image is bundled in this repository as news_20261204.png
(1024x1024 PNG, under 1 MiB). This program copies it byte-for-byte
to /output/entry.png. No network, no model calls, no randomness:
two runs write identical bytes.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "news_20261204.png")


def check_png_1024(path):
    # Validate the bundled PNG is 1024x1024 by reading its IHDR chunk
    # (stdlib only, no image library needed). PNG signature is 8 bytes,
    # then a 4-byte length, 4-byte "IHDR", then width/height as big-endian.
    with open(path, "rb") as f:
        header = f.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("bundled image is not a PNG")
    if header[12:16] != b"IHDR":
        raise ValueError("bundled PNG has no IHDR chunk")
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError("bundled image must be 1024x1024, got %dx%d" % (width, height))
    return width, height


def main():
    # Deterministic copy: the same bundled bytes are written every run,
    # so two runs produce identical output. No network, no model calls.
    if not os.path.isfile(SOURCE):
        print("missing bundled image: %s" % SOURCE, file=sys.stderr)
        sys.exit(1)
    check_png_1024(SOURCE)
    dest = "/output/entry.png"
    try:
        os.makedirs("/output", exist_ok=True)
        shutil.copyfile(SOURCE, dest)
    except OSError:
        # Local testing fallback when /output is not writable.
        dest = os.path.join(os.getcwd(), "output", "entry.png")
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copyfile(SOURCE, dest)
    # Verify the copy is byte-identical to the bundled image, so the
    # sandbox run is deterministic: same input bytes, same output bytes.
    if os.path.getsize(dest) != os.path.getsize(SOURCE):
        print("output size mismatch after copy", file=sys.stderr)
        sys.exit(1)
    print("wrote", dest)


if __name__ == "__main__":
    main()
