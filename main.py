#!/usr/bin/env python3
"""Make.fun entry: What Your Phone Battery Really Thinks of You Wins.

The bounty asks for one line of 25 words or fewer in the voice of a
phone battery at 3% charge. This program writes that fixed line
(23 words, 126 characters) to the grading path /output/entry.txt and
mirrors it to ./output/entry.txt for local verification.

Deterministic by construction: the text is a constant, and the code
reads no clock, no randomness, no network, and no environment, so
every run produces byte-identical output.
"""

import os
from pathlib import Path

# The entry line. Kept as one literal so the exact bytes the judge
# reads are visible here and never assembled at runtime.
BATTERY_LINE = (
    "3% left: you watched 47 minutes of a stranger organizing a junk "
    "drawer, then opened Maps like I'd been saving myself for this."
)

GRADING_PATH = "/output/entry.txt"

# Bounty rule: one line of 25 words or fewer. Checked at startup so a
# future edit to the line can never silently break the brief.
MAX_WORDS = 25


def validate_line(line):
    """Fail fast if `line` breaks the bounty's word limit."""
    word_count = len(line.split())
    if word_count > MAX_WORDS:
        raise SystemExit(
            f"entry line is {word_count} words; limit is {MAX_WORDS}"
        )
    return word_count


def write_line(path):
    """Write the entry line plus a trailing newline to `path`."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(BATTERY_LINE + "\n")


def main():
    """Validate the line, then write it to every reachable output path."""
    validate_line(BATTERY_LINE)
    local_path = str(Path.cwd() / "output" / "entry.txt")
    written = []
    # Grading path first; the local mirror is best-effort so a
    # read-only working directory never fails the graded write.
    for path in (GRADING_PATH, local_path):
        try:
            write_line(path)
            written.append(path)
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt to any output path")
    print("\n".join(written))


if __name__ == "__main__":
    main()
