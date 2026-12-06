#!/usr/bin/env python3
"""Last Slice, One Line — entry program.

Writes a single original one-liner, in the voice of the last slice of
pizza left in the box, to /output/entry.txt. Deterministic: the same
text on every run.
"""

import os

LINE = (
    "Everyone saved me for later, and later keeps opening this box "
    "just to sigh and close the lid on me again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
