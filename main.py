#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun bounty entry.

Reads the one-line review from entry.txt next to this script, validates it
(1-200 characters, exactly one line), then writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output) and prints it to stdout.
"""

import os
import sys
from pathlib import Path


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    sys.exit(1)


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"

    try:
        text = source.read_text(encoding="utf-8")
    except FileNotFoundError:
        fail(f"entry.txt not found next to the script ({source})")
    except OSError as exc:
        fail(f"cannot read entry.txt: {exc}")

    entry = text.strip()

    if not entry:
        fail("entry is empty after stripping whitespace")
    if "\n" in entry or "\r" in entry:
        fail("entry must be exactly one line (no newline characters)")
    if len(entry) > 200:
        fail(f"entry is {len(entry)} characters, over the 200-character limit")
    if len(entry) < 1:
        fail("entry must contain at least one character")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(entry + "\n", encoding="utf-8")
        os.chmod(out_path, 0o644)
    except OSError as exc:
        fail(f"cannot write output file: {exc}")

    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
