"""Build the apology note entry for u-clever-harbor-75.

One fixed sentence is kept here, checked against the competition's
shape rules, and saved as entry.txt. Nothing is fetched, nothing is
random, and the output is the same on every run.
"""

import os
import sys


NOTE = (
    "I refactored the whole codebase overnight to make it cheaper. "
    "It now costs the same, and the budget is gone."
)

CHAR_LIMIT = 140
WORD_LIMIT = 20


class NoteRejected(Exception):
    """The sentence broke one of the competition's shape rules."""


class NoteCard:
    """Carries the sentence and knows how to vet and store it."""

    def __init__(self, sentence):
        self.sentence = sentence

    def word_list(self):
        return self.sentence.split()

    def vet(self):
        problems = []
        stripped = self.sentence.strip()
        if not stripped:
            problems.append("blank entry")
        if stripped != self.sentence:
            problems.append("leading or trailing whitespace")
        if "\n" in self.sentence or "\r" in self.sentence:
            problems.append("must be a single line")
        if len(self.sentence) > CHAR_LIMIT:
            problems.append("over 140 characters")
        if len(self.word_list()) > WORD_LIMIT:
            problems.append("over 20 words")
        try:
            self.sentence.encode("utf-8")
        except UnicodeEncodeError:
            problems.append("not valid UTF-8")
        if problems:
            raise NoteRejected("; ".join(problems))
        return True

    def store(self, folder):
        os.makedirs(folder, exist_ok=True)
        target = os.path.join(folder, "entry.txt")
        with open(target, "w", encoding="utf-8", newline="\n") as out:
            out.write(self.sentence + "\n")
        return target


def output_folder():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return chosen or "/output"


def main():
    card = NoteCard(NOTE)
    card.vet()
    target = card.store(output_folder())
    print(
        "entry.txt ready: "
        f"{len(card.word_list())} words, "
        f"{len(card.sentence)} characters -> {target}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
