#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse.

Writes a single-line excuse for being late to work (under 160
characters) to /output/entry.txt. Python 3.13 standard library only,
fully deterministic: the entry is a fixed string, so every run writes
byte-identical output.
"""

import os

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the entry: one line, 145 characters, no trailing newline."""
    return (
        "I got locked out of my laptop and the password reset code was sent "
        "to the laptop I was locked out of, so I spent the morning arguing "
        "with a form."
    )


def write_entry(path: str = OUTPUT_PATH) -> str:
    """Write the entry to ``path`` and return it."""
    entry = get_entry()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    return entry


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
