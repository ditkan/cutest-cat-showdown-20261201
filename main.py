#!/usr/bin/env python3
"""Cutest Cat Picture Showdown entry.

Copies the bundled ``entry.png`` byte-for-byte to the output directory
(``$MAKEFUN_OUTPUT_DIR``, default ``"out"``) as ``entry.png``.

Stdlib only, no network access, deterministic: the same input bytes always
produce the same output bytes.

Before copying, the bundled image is validated against the competition gate
so a bad asset fails loudly instead of silently: it must be a whole PNG,
at most 1024x1024 pixels and at most 1 MiB (1,048,576 bytes).
"""
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")

MAX_BYTES = 1_048_576
MAX_DIM = 1024


def png_dimensions(data):
    """Return (width, height) from a PNG's IHDR chunk, or None."""
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    with open(SRC, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        print(f"entry.png is {len(data)} bytes, over the 1 MiB gate",
              file=sys.stderr)
        return 1
    dims = png_dimensions(data)
    if dims is None:
        print("entry.png is not a whole PNG", file=sys.stderr)
        return 1
    width, height = dims
    if width > MAX_DIM or height > MAX_DIM:
        print(f"entry.png is {width}x{height}, over the 1024x1024 gate",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(data)
    print(f"wrote {out_path} ({width}x{height}, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
