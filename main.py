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


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"Wrote {len(LINE)}-char line to {path}")


if __name__ == "__main__":
    main()
