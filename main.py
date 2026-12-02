#!/usr/bin/env python3
"""Write one microwave excuse, at most 280 characters, to /output/entry.txt.

The program holds a single fixed line and writes it to
/output/entry.txt, so repeated runs agree byte for byte. The microwave
speaks for itself: 47 spins, three minutes of humming, a confident
beep, and food that stayed cold because rotation was always the
whole job description.
"""

import os

# One line, 253 characters: the excuse is the job description.
ENTRY = (
    "I spun the plate 47 times, hummed for three minutes, and beeped "
    "with total confidence. The food is still cold because heating was "
    "never in my job description. I am a carousel with a light bulb "
    "and a dream, and the dream was rotation, not thermodynamics."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 280


def main() -> None:
    size = len(ENTRY)
    if ENTRY != ENTRY.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
