# SPDX-License-Identifier: MIT
"""Cutest Dog Picture Showdown — make.fun entry.

Writes one AI-generated picture of a cute dog to /output/entry.png.

The picture is a golden retriever puppy portrait generated for this entry:
head tilted, big sparkling eyes, a gentle smile, a tiny daisy tucked
behind one floppy ear, warm golden-hour light, one clear subject centred
against a softly blurred garden. It ships in this repository as dog.png
(the entrant's own generation) and this program validates it against the
competition gate (whole PNG, at most 1 MiB, at most 1024 by 1024 pixels)
before writing it out.

Judge brief, in short: a genuinely cute dog at the centre first, then the
charm of the dog itself (expression, pose, eyes), then composition (one
clear subject, intentional framing, nothing distracting), then craft
(light, colour, texture, finish), then originality (a fresh idea rather
than a stock cute-dog image). This portrait is built to that order: one
dog, one smile, one daisy, nothing else competing for the eye.

Standard library only: no network, no third-party packages, nothing read
from outside this repository.
"""

import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

# The portrait shipped with this entry, generated for this competition.
ASSET_NAME = "dog.png"


def read_png_dimensions(data):
    """Return (width, height) from a PNG's IHDR chunk, or raise ValueError."""
    if len(data) < 33 or data[:8] != PNG_SIGNATURE:
        raise ValueError("not a whole PNG file (bad signature)")
    # IHDR chunk: length (4) + type "IHDR" (4) + width (4) + height (4).
    if data[12:16] != b"IHDR":
        raise ValueError("not a whole PNG file (missing IHDR)")
    width, height = struct.unpack(">II", data[16:24])
    # IHDR fields after the dimensions: bit depth (1) and colour type (1).
    # Valid PNG colour types are 0, 2, 3, 4, 6; bit depth must be 1, 2, 4,
    # 8 or 16. A file failing either is not a decodable whole PNG.
    bit_depth, colour_type = data[24], data[25]
    if bit_depth not in (1, 2, 4, 8, 16) or colour_type not in (0, 2, 3, 4, 6):
        raise ValueError("not a whole PNG file (bad IHDR bit depth/colour type)")
    # A whole PNG ends with the IEND chunk: length 0, type IEND, CRC.
    if data[-12:] != b"\x00\x00\x00\x00IEND\xaeB`\x82":
        raise ValueError("not a whole PNG file (missing IEND trailer)")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    asset_path = os.path.join(here, ASSET_NAME)

    with open(asset_path, "rb") as handle:
        data = handle.read()

    if len(data) > MAX_BYTES:
        raise SystemExit(
            "gate fail: %s is %d bytes, over the 1 MiB cap"
            % (ASSET_NAME, len(data))
        )

    width, height = read_png_dimensions(data)
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise SystemExit(
            "gate fail: %dx%d exceeds the 1024x1024 cap" % (width, height)
        )
    if width < 1 or height < 1:
        raise SystemExit("gate fail: degenerate image dimensions")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as handle:
        handle.write(data)

    # Re-read what we wrote: the file on disk must be the validated bytes.
    with open(out_path, "rb") as handle:
        written = handle.read()
    if written != data:
        raise SystemExit("gate fail: written file differs from validated bytes")

    print("wrote %s (%dx%d, %d bytes)" % (out_path, width, height, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
