#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

Writes a single line -- the review a cat would write about its human's
life choices -- to /output/entry.txt. The line is at most 199 characters,
in the cat's own voice: the career, the hours, the money and the
relationships all pass through feline judgment.

The verdict: the human traded daylight for spreadsheets, pays rent on a
windowsill the cat already owns, and files a complaint about the 3 a.m.
zoomies -- the one part of the schedule the cat actually kept.
"""

import os

LINE = (
    "Two stars: my human traded sunlight for spreadsheets, "
    "pays rent on a windowsill I already own, "
    "and complained about my 3 a.m. zoomies \u2014 to me, the landlord."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert LINE.strip() == LINE and LINE.strip(), "line must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
