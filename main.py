#!/usr/bin/env python3
"""Print the funniest excuse for being late to work.

Writes the single entry line to /output/entry.txt (UTF-8)
and also prints it to stdout.
"""

import os

LINE = (
    "A raccoon stole my left shoe and my car keys, then demanded "
    "leftover pizza as ransom; negotiating with that tiny masked "
    "criminal took forty minutes."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
