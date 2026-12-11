#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest restart-required popup line to
/output/entry.txt for the make.fun bounty
u-bryanphan-restart-required-to-update-the-honest-one-38780de7.

Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters,
not only whitespace.
"""

import os
import sys

LINE = (
    "Your 40 tabs have been open since Tuesday. "
    "I am not going to ask why. "
    "Click Restart Now, or I will click it for you at 3 a.m."
)

MAX_CHARS = 199
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not line:
        raise ValueError("entry line is empty")
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("entry line contains a control character")
    # Round-trip through UTF-8 to prove it encodes cleanly.
    line.encode("utf-8").decode("utf-8")


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read the file back and confirm it holds exactly the validated line:
    # a write that silently truncated or re-encoded the text must fail loudly.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise RuntimeError("read-back mismatch: entry.txt does not hold the line")
    validate(written)
    return 0


if __name__ == "__main__":
    sys.exit(main())
