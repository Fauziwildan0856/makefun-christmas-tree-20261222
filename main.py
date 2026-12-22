#!/usr/bin/env python3
"""Entry generator for the make.fun bounty:
"One Line: The Christmas Tree's Complaint on Christmas Morning".

Writes the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output), then reads it back and verifies it matches exactly: one
line, 1-200 characters, no newline/tab, no leading or trailing
whitespace. Standard library only.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Shift report, 6 a.m.: 214 ornaments held, 400 lights blinking in "
    "my eyes, star crooked since December 1st, water bowl dry \u2014 the "
    "cat has claimed my corner."
)

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(text):
    """Raise ValueError if the entry breaks the one-line gate."""
    if not (MIN_LENGTH <= len(text) <= MAX_LENGTH):
        raise ValueError(
            f"entry length {len(text)} outside {MIN_LENGTH}-{MAX_LENGTH}"
        )
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry contains a control character")
    if "  " in text:
        raise ValueError("entry contains a double space")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")


def main():
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")

    written = entry_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise ValueError("read-back verification failed: content mismatch")
    validate(written)

    print(f"entry.txt written: {len(ENTRY)} characters")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
