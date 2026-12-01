#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single original one-line programmer horoscope (128 characters,
under the 160-character limit) to /output/entry.txt. Deterministic:
the same bytes on every run, standard library only.
"""

import os

LINE = (
    "The stars say Thursday's standup will finally name your blocker: "
    "you, three sprints ago, closing your own ticket as 'won't fix'."
)


def main() -> None:
    # The gate requires 1-159 characters, one line, not only whitespace.
    assert 1 <= len(LINE) <= 159, "horoscope must be 1-159 characters"
    assert "\n" not in LINE and LINE.strip(), "horoscope must be a single non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
