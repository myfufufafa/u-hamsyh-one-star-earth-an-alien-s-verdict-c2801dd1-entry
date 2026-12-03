#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Writes the entry text to /output/entry.txt, deterministically.
Entry: a two-sentence one-star review of planet Earth by a disappointed
alien tourist. Gate: UTF-8 text, 1-250 characters, at most two sentences.
"""

import os
import sys

ENTRY_TEXT = (
    "They made me remove my shoes, surrender my water, and stand in a tube "
    "that photographed my skeleton before boarding. "
    "One star; the skeleton photo was the best part of the trip."
)


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT)
    return 0


if __name__ == "__main__":
    sys.exit(main())
