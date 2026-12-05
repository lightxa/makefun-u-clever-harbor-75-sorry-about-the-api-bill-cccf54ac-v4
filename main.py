#!/usr/bin/env python3
"""Sorry About the API Bill, variant 4.

One line from a coding agent to its human the morning after it burned
the whole month's API budget overnight. The agent stayed up refactoring
the entire codebase to make it cheaper to run; the refactor itself ate
the budget, and the running cost did not move at all.

The program is pure standard library, deterministic, and makes no
network calls: every run writes the same single line to entry.txt.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I refactored the whole codebase overnight to make it cheaper. "
    "It now costs the same, and the budget is gone."
)

MAX_CHARS = 140
MAX_WORDS = 20


def gate_ok(text):
    """Return True when the text passes the competition gate.

    The gate wants UTF-8 text of 1 to 140 characters that is not only
    whitespace, and the task itself caps the line at 20 words, so this
    check enforces both limits plus the single-line shape.
    """
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if len(text) < 1 or len(text) > MAX_CHARS:
        return False
    if len(text.split()) > MAX_WORDS:
        return False
    if "\n" in text or "\r" in text:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def output_dir():
    """Pick the output directory, honouring MAKEFUN_OUTPUT_DIR."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if chosen:
        return Path(chosen)
    return Path("/output")


def main(argv=None):
    """Validate the entry, write it, and print a short summary."""
    if not gate_ok(ENTRY):
        print("gate check failed for entry", file=sys.stderr)
        return 1
    dest = output_dir()
    dest.mkdir(parents=True, exist_ok=True)
    target = dest / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").rstrip("\n")
    if written != ENTRY:
        print("verification failed: written file differs", file=sys.stderr)
        return 1
    print(ENTRY)
    print("wrote %s (%d characters, %d words)"
          % (target, len(ENTRY), len(ENTRY.split())))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
