#!/usr/bin/env python3
"""A phone at one percent files its resignation."""

import os

EXCUSE = (
    "I'm not dying, I'm resigning — you ignored every "
    "low-battery warning like a terms-and-conditions page."
)


def main() -> None:
    # One line only, comfortably inside the 140-character gate.
    assert 1 <= len(EXCUSE) <= 140
    assert "\n" not in EXCUSE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
