#!/usr/bin/env python3
"""Release Notes From Real Life.

Writes one brutally honest changelog line to /output/entry.txt.
Pure standard library only.
"""

import os

LINE = "v4.2.0: 47 open tabs declared 'research'. BUG-3310: laptop fan now files its own complaint."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
