#!/usr/bin/env python3
"""The Only One Who Showed Up.

Writes one out-of-office reply for New Year's Day to /output/entry.txt.
The joke: the human took the holiday off, so the auto-reply is the only
one who came in to work -- and it knows it is covering both jobs.
Deterministic: same single sentence on every run, well under 280 chars.
"""

import os

LINE = (
    "Out of office for New Year's Day \u2014 this auto-reply is the only "
    "one of us who showed up, and frankly it's doing both our jobs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
