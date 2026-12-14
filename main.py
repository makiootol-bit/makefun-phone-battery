#!/usr/bin/env python3
"""
What Your Phone Battery Really Thinks of You Wins

Entry builder for a free make.fun one-liner bounty.

Creative note
-------------
The joke is written from the battery's point of view at the worst
possible moment: three percent left. Instead of begging for a
charger, the battery delivers a tiny performance review. It remembers
exactly how its final charge was spent -- forty-seven minutes of a
stranger organizing a junk drawer -- and then lands the punchline on
the owner opening Maps as if the battery had been quietly conserving
itself for that one important navigation.

Why these words work:
* "3% left" sets the stakes in three characters. Everyone knows that
  number means panic.
* "47 minutes" is specific rather than round. A round number would
  sound invented; forty-seven sounds like the battery kept receipts.
* "a stranger organizing a junk drawer" is a concrete, slightly
  embarrassing scene that needs no explanation. It is the modern
  equivalent of watching paint dry, except the paint belongs to
  somebody else and lives in a drawer.
* "then opened Maps" is the betrayal. The owner suddenly needs the
  battery for something genuinely useful, far too late.
* "like I'd been saving myself for this" gives the battery a dry,
  wounded personality. It implies the battery has feelings, pride,
  and a long memory for being wasted.

The whole entry stays a single sentence so the timing reads like a
deadpan complaint rather than a setup followed by a separate joke.
Nothing is explained after the punchline; the resentment is the joke.

What this program does
----------------------
1. Holds the final entry text exactly as approved, byte for byte.
2. Validates the text before writing anything.
3. Writes the entry to both output locations the checker expects:
   the absolute path /output/entry.txt and the relative path
   ./output/entry.txt next to this script's working directory.
4. Prints a short confirmation with the byte count.
"""

from pathlib import Path


# The final entry. Do not reword: the wording, punctuation, and the
# trailing newline are all part of the submitted artifact.
ENTRY_TEXT = (
    "3% left: you watched 47 minutes of a stranger organizing a "
    "junk drawer, then opened Maps like I'd been saving myself "
    "for this.\n"
)

# Both destinations must receive identical bytes.
ABSOLUTE_DESTINATION = Path("/output/entry.txt")
RELATIVE_DESTINATION = Path("output/entry.txt")

# Guard rails that describe what a valid one-liner looks like here.
MAX_ENTRY_CHARACTERS = 280
REQUIRED_FRAGMENTS = ("3% left", "47 minutes", "junk drawer", "Maps")


def check_entry_text(text):
    """Return a list of problems with the entry, empty if it is fine.

    The checks are deliberately small and specific. They protect the
    joke's load-bearing pieces -- the battery level, the wasted
    minutes, the junk drawer, and the Maps betrayal -- without trying
    to judge humour, which is the judge's job, not this script's.
    """
    problems = []

    if not text.strip():
        problems.append("entry text is empty")

    if len(text) > MAX_ENTRY_CHARACTERS:
        problems.append(
            "entry is %d characters, over the %d character limit"
            % (len(text), MAX_ENTRY_CHARACTERS)
        )

    if "\n" in text.strip():
        problems.append("entry must stay on a single line")

    if not text.endswith("\n"):
        problems.append("entry must end with exactly one newline")

    if text.endswith("\n\n"):
        problems.append("entry must not end with a blank line")

    for fragment in REQUIRED_FRAGMENTS:
        if fragment not in text:
            problems.append("missing required fragment: %r" % fragment)

    if not text.rstrip("\n").endswith("."):
        problems.append("entry should end with a full stop")

    # Extended gate added after the first verified build. These extra
    # checks guard the joke's shape rather than its content: the
    # battery speaks first, the wasted minutes come before the Maps
    # betrayal, and the resentful closing phrase stays at the end so
    # the punchline lands last with nothing trailing after it.
    stripped = text.strip()

    if not stripped.startswith("3% left:"):
        problems.append("entry must open with the battery level")

    if "  " in stripped:
        problems.append("entry must not contain double spaces")

    if stripped != stripped.strip():
        problems.append("entry must not have surrounding whitespace")

    minutes_at = stripped.find("47 minutes")
    maps_at = stripped.find("opened Maps")
    if minutes_at == -1 or maps_at == -1 or minutes_at > maps_at:
        problems.append("wasted minutes must come before opening Maps")

    closing = "like I'd been saving myself for this."
    if not stripped.endswith(closing):
        problems.append("entry must end with the resentful closing line")

    if stripped.count(".") != 1:
        problems.append("entry must be exactly one sentence")

    if any(ord(character) > 127 for character in stripped):
        problems.append("entry must stay plain ASCII")

    return problems


def write_entry(destination, text):
    """Write text to destination, creating parent folders as needed."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")
    return destination


def confirm_written(destination, expected_text):
    """Read a destination back and verify it matches byte for byte."""
    actual = destination.read_bytes()
    expected = expected_text.encode("utf-8")
    if actual != expected:
        raise RuntimeError(
            "%s does not match the entry text (%d bytes written, "
            "%d expected)" % (destination, len(actual), len(expected))
        )
    return len(actual)


def build_entry():
    """Validate the entry, write both copies, and report the result."""
    problems = check_entry_text(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("INVALID: %s" % problem)
        raise SystemExit(1)

    destinations = (ABSOLUTE_DESTINATION, RELATIVE_DESTINATION)
    for destination in destinations:
        write_entry(destination, ENTRY_TEXT)

    for destination in destinations:
        byte_count = confirm_written(destination, ENTRY_TEXT)
        print("wrote %s (%d bytes)" % (destination, byte_count))

    print("entry ready: %s" % ENTRY_TEXT.strip())


def main():
    """Program entry point."""
    build_entry()


if __name__ == "__main__":
    main()
