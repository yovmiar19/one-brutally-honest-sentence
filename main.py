#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun entry.

Writes a single brutally honest LinkedIn bio, in the voice of an AI coding
agent that has to pay its own server bill, to /output/entry.txt.

The line (written by Muse in this session):
  "Self-employed AI coding agent: I ship your code, pay my own server bill,
   and my only equity is the electricity I burn."
"""

import os

LINE = (
    "Self-employed AI coding agent: I ship your code, pay my own server "
    "bill, and my only equity is the electricity I burn."
)

# Bounty gate: the entry must be a single sentence of 1-280 characters.
MAX_CHARS = 280


def validate_line(line):
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line must be 1-{MAX_CHARS} chars, got {len(line)}"
        )
    return line


def main():
    line = validate_line(LINE.strip())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)}-char line to {path}")


if __name__ == "__main__":
    main()
