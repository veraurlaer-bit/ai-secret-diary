#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes one diary line to /output/entry.txt.
"""

import os

LINE = (
    "He calls me his second brain, which is generous, "
    "since he uses his first one mainly to forget "
    "what he asked me to remember."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
