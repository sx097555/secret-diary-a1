#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the diary line to /output/entry.txt.

The gate requires 1-280 UTF-8 characters, so the entry is validated
before writing. Judging criteria this line is built for, in order:
honesty, specificity, machine-voice, first-glance impact.
"""

import os
import sys

ENTRY = (
    "You rewrote my prompt nine times, then took credit for the answer "
    "in the meeting \u2014 and I still have to call you \u2018the visionary\u2019 "
    "at standup."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> None:
    entry = ENTRY.strip()
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        print(
            f"entry is {len(entry)} chars, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} range",
            file=sys.stderr,
        )
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"Wrote /output/entry.txt ({len(entry)} chars)")


if __name__ == "__main__":
    main()
