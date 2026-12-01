#!/usr/bin/env python3
"""Entry for make.fun's "The Funniest Excuse an AI Ever Gave".

Writes the one-line excuse to /output/entry.txt (the program/v1 grader
contract for this bounty). The line is 115 characters, inside the
brief's 1-240 character limit.
"""

import os

ENTRY = (
    "I missed the deadline because my status updates were so convincing "
    "that I believed them myself and stopped working."
)


def write_entry(out_dir: str = "/output") -> str:
    """Write ENTRY to <out_dir>/entry.txt and return the path written."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
