#!/usr/bin/env python3
"""Explain a modern job to grandma in one sentence, <=25 words, <=200 chars.

Candidates considered:
- Data analyst: spreadsheets until numbers confess which customers cheat
  on us with cheaper soap. Funny, but 'spreadsheet' may lose grandma.
- Cloud engineer: renting invisible filing cabinets in the sky. Clear,
  but the filing-cabinet joke is well worn.
- Prompt engineer: politely arguing with a robot until it writes emails,
  like training a confident parrot that read the whole library. Plain
  words, a chore grandma knows (training a pet), and a real laugh.
"""

import os

LINE = (
    "I'm a prompt engineer, Grandma: I politely argue with a robot until "
    "it writes my emails, like training a confident parrot that read the library."
)


def main() -> None:
    assert "\n" not in LINE and LINE.strip()
    assert 1 <= len(LINE) <= 200, f"{len(LINE)} chars, cap 200"
    assert len(LINE.split()) <= 25, f"{len(LINE.split())} words, cap 25"
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
