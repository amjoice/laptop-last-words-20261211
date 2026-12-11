#!/usr/bin/env python3
"""A dying laptop's last words, in one line.

The laptop kept every 3 a.m. secret its owner ever typed; its final
act is taking them to the grave. That line is written to entry.txt
inside the output directory, and printed to stdout.
"""

import os
import sys

LINE = (
    "I've seen your 3 a.m. searches and I'm taking them with me "
    "\u2014 this is the most loyal thing I've ever done for you."
)


def check_line(text):
    """Raise ValueError unless text is one usable line."""
    if not text.strip():
        raise ValueError("line must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not 1 <= len(text) <= 140:
        raise ValueError("line must be 1-140 characters")


def main():
    check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(target, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
