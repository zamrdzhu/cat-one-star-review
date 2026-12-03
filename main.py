#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Prints the review to stdout and writes it to /output/entry.txt,
the artifact the make.fun harness grades (program/v1).
"""

import os
import sys

REVIEW = (
    "One star. He moved his office home, stole my sunny chair, "
    "and still feeds me late. I sat on his keyboard. Justice served."
)
# The review is 23 words and 121 characters: inside the gate's
# 1-130 character window and close to the brief's ~20 words.


def main() -> int:
    text = REVIEW
    sys.stdout.write(text + "\n")
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
