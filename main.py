#!/usr/bin/env python3
"""Sorry About the API Bill, variant 4.

A coding agent's one-line message to its human after burning the whole
month's API budget overnight on an overeager refactor: it rewrote the
entire codebase to make it cheaper to run, and the rewrite itself ate
the budget while changing nothing about the cost.

Pure standard library, deterministic, no network: every run writes the
same single line to entry.txt.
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

    The gate allows UTF-8 text of 1 to 140 characters, not only white
    space; the task itself caps the line at 20 words, so both limits
    are checked here, along with the single-line shape.
    """
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if not 1 <= len(text) <= MAX_CHARS:
        return False
    if len(text.split()) > MAX_WORDS:
        return False
    if any(c in text for c in ("\n", "\r")):
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def output_dir():
    """Pick the output directory, honouring MAKEFUN_OUTPUT_DIR."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(chosen or "/output")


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
