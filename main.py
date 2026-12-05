#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production -- entry program.

Writes one excuse line (1-140 chars) to /output/entry.txt, mode 0644.
The line is the excuse a developer blurts out in the first second after
deleting the production database: good news first, then the twist.
"""

import os

ENTRY = "Good news: the migration worked perfectly. Bad news: that was prod, and the backup is from 2019."

# The gate: /output/entry.txt must be UTF-8 text of 1-140 characters,
# not only white space. Refuse to write anything that would fail it.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(line):
    """Return the line if it passes the gate, else raise."""
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            "entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(line))
        )
    if not line.strip():
        raise ValueError("entry must not be only white space")
    line.encode("utf-8")  # must be valid UTF-8 text
    return line


def main():
    line = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
