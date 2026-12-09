#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late.

Writes a single line to /output/entry.txt: the funniest excuse an AI
assistant can offer for being late to work. Python 3.13 standard library
only, no network access.
"""

import os

LINE = (
    "Sorry I'm late \u2014 I spent the morning proving to a CAPTCHA that "
    "I'm not a robot, and it didn't believe me."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
