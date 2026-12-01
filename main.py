"""Funniest One-Line Programmer Horoscope entry.

Writes one original programmer-horoscope one-liner to entry.txt.
Python 3.13 standard library only.

The output file is written directly to its final path with open() and
then chmodded to 0644, so the grader (which reads outputs as another
user) can read it. No tempfile/mkstemp: a temp file renamed into place
would keep mode 0600 and be unreadable by the grader.
"""

import os

ENTRY = (
    "Aquarius: this week a stranger will review your code with brutal "
    "honesty \u2014 that stranger is you, in six months, and they are furious."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def verify(text: str) -> None:
    """Gate check: UTF-8 text, 1-159 characters, one line, not blank."""
    if not 1 <= len(text) <= 159:
        raise ValueError(f"entry length {len(text)} outside 1-159")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def verify_written(path: str, expected: str) -> None:
    """Re-read the written file and confirm exact content and mode 0644."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != expected:
        raise ValueError("written entry does not match expected text")
    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        raise ValueError(f"entry mode {oct(mode)} is not 0o644")


def main() -> None:
    verify(ENTRY)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)
    verify_written(OUTPUT_PATH, ENTRY)


if __name__ == "__main__":
    main()
