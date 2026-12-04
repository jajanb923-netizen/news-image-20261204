#!/usr/bin/env python3
"""Entry program for news-image-20261204: copy the front-page image to
the output directory and prove the copy is exact.

The picture itself was drawn beforehand (work/draw.py) from the verified
news of Friday 4 December 2026; this program only places its bytes at
/output/entry.png, checks the gate limits (PNG, at most 1 MiB, at most
1024x1024), and refuses to finish unless the written file hashes exactly
like the source. Standard library only, no network, deterministic: the
same input bytes always produce the same output bytes.
"""
import hashlib
import os
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"
MAX_BYTES = 1048576
MAX_SIDE = 1024


def load_image():
    here = Path(__file__).resolve().parent
    data = (here / SOURCE_NAME).read_bytes()
    if len(data) == 0:
        raise ValueError("entry image is empty")
    if len(data) > MAX_BYTES:
        raise ValueError("entry image exceeds 1 MiB")
    return data


def png_size(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry image is not a PNG")
    if not data.endswith(b"IEND\xaeB`\x82"):
        raise ValueError("entry image is truncated (no IEND trailer)")
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width > MAX_SIDE or height > MAX_SIDE:
        raise ValueError("entry image exceeds 1024x1024")
    return width, height


def fingerprint(data):
    return hashlib.sha256(data).hexdigest()


def place_copy(data):
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / SOURCE_NAME
    target.write_bytes(data)
    back = target.read_bytes()
    if fingerprint(back) != fingerprint(data):
        raise ValueError("written copy does not match the source")
    return target


def main():
    try:
        data = load_image()
        width, height = png_size(data)
        target = place_copy(data)
    except (OSError, ValueError) as err:
        print(f"entry failed: {err}", file=sys.stderr)
        return 2
    print(f"wrote {target} ({width}x{height}, {len(data)} bytes, "
          f"sha256 {fingerprint(data)})")
    return 0


sys.exit(main())
