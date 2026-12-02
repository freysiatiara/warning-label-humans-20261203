#!/usr/bin/env python3
"""Write the most honest warning label for humans to /output/entry.txt.

Stdlib only. Writes with plain open/write and chmod 0644.
"""

import os

ENTRY = "WARNING: This human will check the fridge twice, knowing nothing new has arrived."
OUTPUT_PATH = "/output/entry.txt"


def validate(entry):
    """Guard the gate: one line, 1-180 chars, at most 25 words, not blank."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be blank")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > 180:
        raise ValueError("entry exceeds 180 characters")
    if len(entry.split()) > 25:
        raise ValueError("entry exceeds 25 words")


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
