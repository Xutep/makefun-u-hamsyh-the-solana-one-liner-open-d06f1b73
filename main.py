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

MAX_CHARS = 200


def validate_line(text: str) -> str:
    """Gate the line the way the sealed scorer does: 1-200 chars, not blank."""
    line = text.strip()
    if not line:
        raise ValueError("line must not be only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} cap")
    return line


def build_line() -> str:
    return validate_line(LINE)


def main() -> None:
    text = build_line()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
