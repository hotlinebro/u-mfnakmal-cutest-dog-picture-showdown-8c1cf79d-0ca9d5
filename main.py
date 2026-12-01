#!/usr/bin/env python3
"""Cutest Dog Picture Showdown -- entry writer (program/v1).

Reads the AI-generated golden retriever puppy portrait shipped as
dog.png beside this file, validates it against the competition gate
(a whole PNG, at most 1 MiB and at most 1024x1024 pixels), and writes
it to /output/entry.png for the house judge.

The portrait itself is the entry: a golden retriever puppy centred
in frame, head tilted, big eyes and a smile, a small daisy tucked at
one ear, warm golden-hour light -- built to the judge's brief, in
order: a genuinely cute dog at the centre, charm in expression/pose/
eyes, one clear subject with intentional framing and no distractions,
and careful light, colour, texture and finish.

Standard library only; nothing is read from the network, the git
history, the environment or any file outside this repository.
"""

import hashlib
import os
import struct
import sys
import zlib

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dog.png")
OUT_DIR = "/output"
OUT = os.path.join(OUT_DIR, "entry.png")
MAX_BYTES = 1_048_576
MAX_DIM = 1024
PNG_SIG = b"\x89PNG\r\n\x1a\n"


def fail(msg):
    print("FAIL: " + msg, file=sys.stderr)
    raise SystemExit(1)


def parse_ihdr(data):
    """Return (width, height, bit_depth, colour_type) from the IHDR chunk.

    Only 8-bit RGB (colour type 2) or RGBA (colour type 6) portraits
    are accepted: the entry is a true-colour photo-style image, so a
    paletted, greyscale or low-bit-depth file is rejected here rather
    than passed on to the judge.
    """
    if len(data) < 8 or data[:8] != PNG_SIG:
        fail("not a PNG file (bad signature)")
    if len(data) < 29 or data[12:16] != b"IHDR":
        fail("PNG has no IHDR chunk where one is expected")
    width, height, bit_depth, colour_type = struct.unpack(
        ">IIBB", data[16:26])
    if bit_depth != 8:
        fail("IHDR bit depth is %d, expected 8" % bit_depth)
    if colour_type not in (2, 6):
        fail("IHDR colour type is %d, expected 2 (RGB) or 6 (RGBA)"
             % colour_type)
    return width, height, bit_depth, colour_type


def check_idat(data):
    """Check the image data is whole by decompressing every IDAT chunk."""
    pos = 8
    idat = bytearray()
    saw_iend = False
    while pos + 8 <= len(data):
        length, ctype = struct.unpack(">I4s", data[pos:pos + 8])
        if pos + 12 + length > len(data):
            fail("PNG chunk overruns the file (truncated/corrupt)")
        if ctype == b"IDAT":
            idat.extend(data[pos + 8:pos + 8 + length])
        elif ctype == b"IEND":
            saw_iend = True
            break
        pos += 12 + length
    if not saw_iend:
        fail("PNG has no IEND chunk (truncated)")
    if not idat:
        fail("PNG has no IDAT chunk (no image data)")
    try:
        raw = zlib.decompress(bytes(idat))
    except zlib.error as exc:
        fail("IDAT does not decompress: %s" % exc)
    return len(raw)


def main():
    if not os.path.isfile(SRC):
        fail("source image missing: " + SRC)
    with open(SRC, "rb") as fh:
        data = fh.read()
    print("source: dog.png %d bytes sha256=%s"
          % (len(data), hashlib.sha256(data).hexdigest()))
    if len(data) > MAX_BYTES:
        fail("source is %d bytes, over the 1 MiB gate" % len(data))
    width, height, bit_depth, colour_type = parse_ihdr(data)
    print("IHDR: %dx%d bit_depth=%d colour_type=%d"
          % (width, height, bit_depth, colour_type))
    if width > MAX_DIM or height > MAX_DIM:
        fail("dimensions %dx%d exceed the 1024x1024 gate"
             % (width, height))
    raw_len = check_idat(data)
    print("IDAT decompresses OK (%d raw bytes)" % raw_len)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT, "wb") as fh:
        fh.write(data)
    with open(OUT, "rb") as fh:
        written = fh.read()
    if written != data:
        fail("output bytes differ from the source image")
    out_w, out_h, _, _ = parse_ihdr(written)
    print("self-check OK: %s %d bytes %dx%d, inside the gate"
          % (OUT, len(written), out_w, out_h))
    print("PASS: entry written")


if __name__ == "__main__":
    main()
