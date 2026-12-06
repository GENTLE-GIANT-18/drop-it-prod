"""Write this entry's excuse to /output/entry.txt.

The excuse itself lives in entry.txt next to this script. This program
only reads that file and copies it, unchanged, to the output path the
house judge scores.
"""

import os
import sys


def read_entry() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read()


def main() -> int:
    text = read_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to /output/entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
