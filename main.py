#!/usr/bin/env python3
"""Shift Report, 6 A.M. — one-line Christmas tree complaint entry.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and verifies it by reading it back.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Shift report, 6 a.m.: 214 ornaments held, 400 lights blinking in my "
    "eyes, star crooked since December 1st, water bowl dry — the cat has "
    "claimed my corner."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    """Raise ValueError if the entry breaks the one-line gate."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS} characters"
        )
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing spaces")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if any(not char.isprintable() for char in text):
        raise ValueError("entry must contain only printable characters")


def main() -> int:
    validate(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")

    written = output_path.read_text(encoding="utf-8")
    if written != ENTRY:
        raise ValueError("read-back verification failed: file content differs")
    validate(written)

    print(f"Wrote {len(written)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
