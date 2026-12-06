"""News-image entry for 6 December 2026: copy the rendered front page
(entry.png, drawn by draw_image.py in this repository) to the output
directory as entry.png. Standard library only, no network, deterministic:
the same bytes are written on every run.
"""
import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def fail(message):
    print(f"main.py: {message}", file=sys.stderr)
    raise SystemExit(1)


def read_picture(path):
    try:
        with open(path, "rb") as handle:
            return handle.read()
    except OSError as exc:
        fail(f"cannot read {path}: {exc}")


def check_png(data, name):
    if len(data) > MAX_BYTES:
        fail(f"{name} is {len(data)} bytes (max {MAX_BYTES})")
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        fail(f"{name} is not a PNG file")
    if len(data) < 24 or data[12:16] != b"IHDR":
        fail(f"{name} has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_SIDE or height > MAX_SIDE or width < 1 or height < 1:
        fail(f"{name} is {width}x{height} pixels (max {MAX_SIDE}x{MAX_SIDE})")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dest = os.path.join(out_dir, "entry.png")
    data = read_picture(source)
    width, height = check_png(data, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    with open(dest, "wb") as handle:
        handle.write(data)
    written = read_picture(dest)
    if written != data:
        fail(f"{dest} does not match entry.png after writing")
    print(f"entry.png: {len(data)} bytes, {width}x{height}, -> {dest}")


if __name__ == "__main__":
    main()
