#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes one line of last words from a phone at 1% battery to /output/entry.txt.
Python 3.13, standard library only, deterministic: the same line on every run.
"""

import os

TEXT = "My first words were 'your storage is almost full.' My last words, at 1%: 'your storage is almost full.'"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
