#!/usr/bin/env python3
"""Copy the stored excuse text to the output directory, byte for byte.

The text itself lives in entry.txt beside this file so the program is a
deterministic copier: same bytes in, same bytes out, on every run.
"""
import os
from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.txt"
    data = source.read_bytes()
    text = data.decode("utf-8")
    if not 1 <= len(text) <= 180 or not text.strip():
        raise ValueError("entry.txt must be 1-180 characters of non-blank UTF-8 text")
    if len(text.split()) > 25:
        raise ValueError("entry.txt must be at most 25 words")
    # The harness sets MAKEFUN_OUTPUT_DIR; /output is the documented fallback.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.txt"
    destination.write_bytes(data)
    # Read back and confirm the copy is byte-identical before exiting clean.
    if destination.read_bytes() != data:
        raise OSError("written entry.txt does not match the stored text")


if __name__ == "__main__":
    main()
