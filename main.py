#!/usr/bin/env python3
"""Cat's Out-of-Office.

The owner is on vacation, so the cat sets its own auto-reply: the
house-sitter is demoted, the sunbeam is claimed, and meetings move to
3 a.m. Writes the one-line reply to /output/entry.txt (UTF-8, 1-200 chars).
"""

import os
import sys

LINE = (
    "Out of office until Monday: I've demoted the house-sitter to emergency "
    "can-opener, claimed the 2 p.m. sunbeam as my corner office, and moved "
    "all meetings to a 3 a.m. hallway sprint."
)

assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"


def output_path():
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return os.path.join(override, "entry.txt")
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    print(f"chars: {len(LINE)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
