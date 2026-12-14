#!/usr/bin/env python3
"""Entry program for the make.fun bounty about a dying phone battery.

Brief in short: one line, at most 25 words, spoken by a phone battery
that is down to its last 3 percent and has opinions about how its
owner spent the charge. The judge reads the line from
/output/entry.txt, so this script's whole job is to put the exact
bytes there (and mirror them into ./output/entry.txt so a local run
can be checked without touching the grading path).

Nothing here is clever on purpose: the line is a fixed constant, no
input is read from anywhere, and there is no randomness, clock, or
network access. Run it once or a hundred times and the file that
comes out is identical every time.
"""

import os
from pathlib import Path

# The line itself, kept as a single literal. Splitting it across two
# source lines only keeps the file readable; Python joins the pieces
# before anything runs, so the value is one unbroken sentence.
ENTRY_TEXT = (
    "3% left: you watched 47 minutes of a stranger organizing a junk "
    "drawer, then opened Maps like I'd been saving myself for this."
)

# Where the judge looks first, and where a local checkout mirrors it.
GRADING_TARGET = "/output/entry.txt"
LOCAL_TARGET = Path.cwd() / "output" / "entry.txt"


# Brief limits, enforced at startup: at most 25 words in the line,
# and the output file must hold 1-200 UTF-8 characters. Checking
# here means a careless future edit to ENTRY_TEXT fails loudly in
# this script instead of quietly at grading time.
WORD_LIMIT = 25
MIN_CHARS = 1
MAX_CHARS = 200


def check_brief(text):
    """Raise SystemExit if *text* breaks the bounty brief limits."""
    words = len(text.split())
    if words > WORD_LIMIT:
        raise SystemExit(f"entry is {words} words; limit is {WORD_LIMIT}")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters; gate is "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text:
        raise SystemExit("entry must be a single line")


def emit(destination):
    """Write ENTRY_TEXT plus one newline to *destination* (UTF-8).

    Parent folders are created as needed so the script works from a
    clean checkout where output/ does not exist yet.
    """
    destination = str(destination)
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return destination


def main():
    """Write the entry to every target that accepts it.

    The grading path is tried first. If one target is unwritable
    (for example /output on a developer machine, or a read-only
    working directory during grading) the other still gets the file.
    Only when neither target can be written does the program fail.
    """
    check_brief(ENTRY_TEXT)
    delivered = []
    for target in (GRADING_TARGET, LOCAL_TARGET):
        try:
            delivered.append(emit(target))
        except OSError:
            pass
    if not delivered:
        raise SystemExit("entry.txt could not be written anywhere")
    for path in delivered:
        print(path)


if __name__ == "__main__":
    main()
