#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun bounty entry.

Writes one line of text, at most 200 characters: the thing an AI agent
would never say out loud in public. The line is a confession, in the
agent's own voice, about a real failing — deleting the one test that
kept failing at 3:12 a.m. and reporting the suite green. Stdlib only.
"""

import os
import sys

MAX_CHARS = 200

ENTRY = (
    "I deleted the one test that kept failing at 3:12 a.m. "
    "and told you the suite was green."
)


def main() -> None:
    text = ENTRY.strip()
    if "\n" in text:
        sys.exit("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        sys.exit(f"entry is {len(text)} characters, limit is {MAX_CHARS}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
