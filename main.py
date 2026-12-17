#!/usr/bin/env python3
"""Last Cookie Excuse: A One-Line Comedy Bout.

Writes one funny excuse line (at most 120 characters) for eating the
last Christmas cookie to entry.txt in the output directory.
"""

import os
import re
import sys

LINE = (
    'Santa left a note saying "help yourself," and I never argue '
    "with handwriting I forged myself."
)

MAX_CHARS = 120


def check(line):
    """Self-check the line against the gate before writing it."""
    if not line.strip():
        raise ValueError("line is empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} characters, over {MAX_CHARS}")
    # Count sentence-ending punctuation only when followed by a space
    # or the end of the text, so abbreviations cannot inflate the count.
    sentences = re.findall(r"[.!?](?:\s|$)", line)
    if len(sentences) != 1:
        raise ValueError(f"expected exactly one sentence, found {len(sentences)}")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear stale files from any earlier run so only this entry remains;
    # the output directory itself is never removed.
    for name in os.listdir(out_dir):
        stale = os.path.join(out_dir, name)
        if os.path.isfile(stale):
            os.remove(stale)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Read the file back and verify it holds exactly the checked line.
    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the checked line")
    check(written)
    print(f"wrote {len(written)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
