#!/usr/bin/env python3
"""One-Line Memecoin Pitch: CatRentCoin.

Writes one invented memecoin pitch line (1-160 chars) to /output/entry.txt.
The coin charges cats rent; the line is delivered with a straight face.
"""

import os

LINE = (
    "CatRentCoin charges cats rent — my cat knocked over 3 glasses "
    "at 4:12 AM and now owes a security deposit."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
