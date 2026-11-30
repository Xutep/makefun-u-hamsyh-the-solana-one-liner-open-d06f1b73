#!/usr/bin/env python3
"""The Solana One-Liner Open — writes a single pitch line to /output/entry.txt.

Deterministic, stdlib-only. The line pitches the Solana network itself
(fast settlement for anyone) to someone who has never used it: no coin,
no price, no promised return, plain words for people outside crypto.
"""

import os

LINE = (
    "On Solana, money moves at the speed of a text message "
    "\u2014 no bank, no waiting room, just send and it\u2019s there."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert text.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
