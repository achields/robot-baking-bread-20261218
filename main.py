#!/usr/bin/env python3
"""Write the robot-baking-bread entry image for the Make.fun competition.

Gate: /output/entry.png must be a whole PNG/JPEG of at most 1 MiB and
exactly 1024x1024. The artwork lives in assets/entry.jpg (a 1024x1024
JPEG of a tiny round kitchen robot triumphantly hoisting a sourdough
loaf almost as big as itself, one side puffed like a balloon and the
other sagging over the board). This script validates the asset against
the gate before writing it to $MAKEFUN_OUTPUT_DIR/entry.png (default
/output/entry.png).
"""

import hashlib
import os
import struct
import sys

EXPECTED_SHA256 = "1ffd4be609c9a96fa0438a4238a6031198031c6d23382dfc29d3eb5d3e262541"
MAX_BYTES = 1024 * 1024
WIDTH = 1024
HEIGHT = 1024


def load_asset():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "assets", "entry.jpg")
    with open(path, "rb") as f:
        return f.read()


def parse_jpeg(data):
    """Walk JPEG markers; return (width, height, components, scan_bytes)."""
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        raise ValueError("missing JPEG SOI marker")
    if data[-2:] != b"\xff\xd9":
        raise ValueError("missing JPEG EOI marker")
    pos = 2
    width = height = components = None
    scan = b""
    while pos < len(data) - 1:
        if data[pos] != 0xFF:
            raise ValueError(f"expected marker at offset {pos}")
        marker = data[pos + 1]
        if marker == 0xD9:  # EOI
            break
        if marker == 0x01 or 0xD0 <= marker <= 0xD8:
            pos += 2
            continue
        if pos + 4 > len(data):
            raise ValueError("truncated segment header")
        length = struct.unpack(">H", data[pos + 2 : pos + 4])[0]
        if length < 2 or pos + 2 + length > len(data):
            raise ValueError("truncated segment")
        segment = data[pos + 4 : pos + 2 + length]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/1/2
            if len(segment) < 6:
                raise ValueError("short SOF segment")
            height = struct.unpack(">H", segment[1:3])[0]
            width = struct.unpack(">H", segment[3:5])[0]
            components = segment[5]
        elif marker == 0xDA:  # SOS: entropy-coded data follows
            scan = data[pos + 2 + length : -2]
            break
        pos += 2 + length
    if width is None:
        raise ValueError("no SOF segment found")
    if not scan:
        raise ValueError("no SOS scan data found")
    return width, height, components, scan


def validate(data):
    if not data:
        raise ValueError("asset is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(f"asset is {len(data)} bytes, over the 1 MiB gate")
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"asset sha256 {digest} != expected {EXPECTED_SHA256}")
    width, height, components, scan = parse_jpeg(data)
    if (width, height) != (WIDTH, HEIGHT):
        raise ValueError(f"dimensions {width}x{height}, gate wants {WIDTH}x{HEIGHT}")
    if components != 3:
        raise ValueError(f"{components} colour components, expected 3 (YCbCr)")
    # Non-blank check: a real photo-like render spreads across byte values.
    distinct = len(set(scan))
    if distinct < 200:
        raise ValueError(f"scan data looks blank: only {distinct} distinct bytes")
    mean = sum(scan) / len(scan)
    variance = sum((b - mean) ** 2 for b in scan[::37]) / len(scan[::37])
    if variance < 500:
        raise ValueError(f"scan data looks flat: sampled variance {variance:.0f}")
    return width, height, distinct, variance


def main():
    data = load_asset()
    width, height, distinct, variance = validate(data)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as f:
        f.write(data)
    # Read back and re-validate what actually landed on disk, so a
    # truncated or corrupted write fails here instead of at the gate.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("written entry.png differs from the validated asset")
    validate(written)
    print(
        f"wrote {out_path} ({len(data)} bytes, JPEG {width}x{height}, "
        f"{distinct} distinct scan bytes, variance {variance:.0f})"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
