#!/usr/bin/env python3
"""Entry program for the make.fun bounty
"Sum up 4 December's world news in one image".

The image itself is pre-rendered and shipped in this repository as
news_20261204.png (1024x1024 PNG). This program only copies it,
byte for byte, to /output/entry.png so the run is fully deterministic:
no network, no randomness, no model calls, standard library only.

这张图汇总了 2026 年 12 月 4 日的世界新闻，头条是委内瑞拉反对派领袖
冈萨雷斯回国；其他要闻包括萨罗夫核基地爆炸、加沙部署 500 名国际部队、
霍尔木兹海峡 LNG 运输船遇袭、俄罗斯召见英法大使、特朗普签署许可改革。
"""

import os
import shutil
import struct
import sys

IMAGE_NAME = "news_20261204.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024


def check_png(path):
    """Read the IHDR chunk and confirm the image is 1024x1024."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file: %s" % path)
    if header[12:16] != b"IHDR":
        raise ValueError("PNG has no IHDR chunk: %s" % path)
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            "expected %dx%d, got %dx%d"
            % (EXPECTED_WIDTH, EXPECTED_HEIGHT, width, height)
        )
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    check_png(source)
    expected_bytes = os.path.getsize(source)

    for target_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(target_dir, exist_ok=True)
            target = os.path.join(target_dir, "entry.png")
            shutil.copyfile(source, target)
            if os.path.getsize(target) != expected_bytes:
                raise IOError(
                    "copied file size mismatch: %s (expected %d bytes, got %d)"
                    % (target, expected_bytes, os.path.getsize(target))
                )
            print("wrote %s (%d bytes)" % (target, expected_bytes))
            return 0
        except OSError as error:
            last_error = error
            continue
    print("could not write entry.png: %s" % last_error, file=sys.stderr)
    return 1


if __name__ == "__main__":
    sys.exit(main())
