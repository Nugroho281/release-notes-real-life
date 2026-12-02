#!/usr/bin/env python3
"""Release Notes From Real Life.

Writes one brutally honest changelog line to /output/entry.txt.
Pure standard library only.
"""

import os

LINE = "v4.2.0: 47 open tabs declared 'research'. BUG-3310: laptop fan now files its own complaint."
MAX_LINE_LENGTH = 160

# Changelog fragments, kept as named module constants so the line's
# wording lives in one place and is easy to review or swap.
VERSION = "v4.2.0"
TABS_NOTE = "47 open tabs declared 'research'."
BUG_NOTE = "BUG-3310: laptop fan now files its own complaint."


def build_line(version, tabs_note, bug_note):
    """Assemble one changelog line and enforce the length guard.

    Each fragment is stripped first so stray extra whitespace can
    never sneak a double space into the final line.

    Raises ValueError with a clear message if the assembled line
    exceeds MAX_LINE_LENGTH (rules cap: 160 characters).
    """
    line = ": ".join([version.strip(), " ".join(
        part.strip() for part in (tabs_note, bug_note)
    )])
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"changelog line is {len(line)} chars, "
            f"over the {MAX_LINE_LENGTH}-char limit"
        )
    return line


def main():
    line = build_line(VERSION, TABS_NOTE, BUG_NOTE)
    assert line == LINE, "refactor changed the changelog line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
