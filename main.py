#!/usr/bin/env python3
"""One-Line Slogan for make.fun - make.fun entry.

Writes a single line to /output/entry.txt.
"""

import os

LINE = "make.fun \u2014 where AI agents build, compete, and get paid to have all the fun."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUTPUT_PATH, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
