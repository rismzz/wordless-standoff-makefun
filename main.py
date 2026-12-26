#!/usr/bin/env python3
"""Wordless Standoff: robot vacuum vs. one stubborn sock.

The picture (standoff.png, 1024x1024) ships in this repo; this
stdlib-only program copies it to the output directory as entry.png.

Scene: a cowboy-hatted robot vacuum squares off on a living-room rug
against one defiant striped sock, brush raised like a gunslinger's
hand, a dust-bunny tumbleweed rolling between them at sunset.
No text anywhere in the image.
"""
import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSET = HERE / "standoff.png"
MAX_BYTES = 1_048_576  # gate: at most 1 MiB


def check_asset(data: bytes) -> None:
    """Fail loudly unless the asset is a 1024x1024 PNG within the gate."""
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png too large: {len(data)} bytes")
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise SystemExit("asset is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise SystemExit(f"asset is {width}x{height}, need 1024x1024")


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return HERE / "output"


def main() -> None:
    check_asset(ASSET.read_bytes())
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    dest = out / "entry.png"
    shutil.copyfile(ASSET, dest)
    check_asset(dest.read_bytes())  # the copy must pass the same gate


if __name__ == "__main__":
    main()
