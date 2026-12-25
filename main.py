#!/usr/bin/env python3
"""Write one funny excuse for being late because a cat sat on the shoes."""

import os

ENTRY = (
    "Sorry I'm late for the 9am \u2014 my cat claimed my warm shoes, "
    "won't blink, and my treat-based hostage negotiation just raised "
    "her demands to tuna."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 159, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
