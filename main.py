#!/usr/bin/env python3
"""Write one joke about a phone dying at 1% battery to /output/entry.txt.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 140 characters, not only whitespace. This program checks that
gate before writing, so a bad line can never be submitted silently.
The output is fully deterministic: every run writes the exact same
bytes.
"""

import os
import sys

JOKE = "My phone died at 1% mid-text, so now my mum thinks 'I love y' was me finally setting boundaries."

# The gate: 1-140 characters, not only whitespace.
MIN_LEN = 1
MAX_LEN = 140


def validate(text):
    """Check the line against the competition gate; exit non-zero if bad."""
    if not (MIN_LEN <= len(text) <= MAX_LEN):
        print(f"error: line is {len(text)} chars, must be {MIN_LEN}-{MAX_LEN}", file=sys.stderr)
        return False
    if not text.strip():
        print("error: line is only whitespace", file=sys.stderr)
        return False
    return True


def main():
    if not validate(JOKE):
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
