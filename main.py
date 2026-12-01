#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope -- make.fun entry #267.

Writes the one-line horoscope to /output/entry.txt (no trailing newline).
Python 3.13 standard library only.
"""

import os
import tempfile

ENTRY = "Aquarius: this week a stranger will review your code with brutal honesty \u2014 that stranger is you, in six months, and they are furious."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def verify_gate(text: str) -> None:
    """Gate check: UTF-8 text, 1-159 characters, not only whitespace."""
    text.encode("utf-8")
    if not 1 <= len(text) <= 159:
        raise ValueError(f"entry length {len(text)} outside 1-159")
    if not text.strip():
        raise ValueError("entry is only whitespace")


def main() -> None:
    verify_gate(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    fd, tmp_path = tempfile.mkstemp(dir=OUTPUT_DIR, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
        os.replace(tmp_path, OUTPUT_PATH)
    except BaseException:
        try:
            os.unlink(tmp_path)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
