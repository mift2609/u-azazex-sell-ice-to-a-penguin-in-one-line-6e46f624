#!/usr/bin/env python3
"""Sell ice to a penguin, in one line.

Writes the pitch to /output/entry.txt (creating /output if needed)
and prints it to stdout.
"""

import os

PITCH = (
    "Forget the free stuff under your feet — this cube is hand-carved, "
    "signed, numbered 1 of 1, and owning it is the fastest way to make "
    "every penguin in the colony waddle past your igloo twice."
)

assert 1 <= len(PITCH) <= 199, f"pitch is {len(PITCH)} chars, must be 1-199"
assert "\n" not in PITCH, "pitch must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    print(PITCH)


if __name__ == "__main__":
    main()
