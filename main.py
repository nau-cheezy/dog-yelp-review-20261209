#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review - make.fun bounty entry.

Reads the review from entry.txt next to this script and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), then prints it.
"""

import os
import sys

MAX_CHARS = 200


def load_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read().strip()


def main():
    entry = load_entry()
    if not entry or len(entry) > MAX_CHARS:
        sys.stderr.write("ERROR: entry must be 1-%d characters, got %d\n" % (MAX_CHARS, len(entry)))
        return 1
    # The bounty asks for one line: refuse embedded line breaks instead of
    # silently writing a multi-line file.
    if "\n" in entry or "\r" in entry:
        sys.stderr.write("ERROR: entry must be a single line\n")
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Rebuild 2026-12-09: rewritten in a fresh session so this session's
# transcript contains the full file contents (valid session chain for the
# transcript bundle). Entry text unchanged, byte-for-byte.
