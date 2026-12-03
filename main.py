#!/usr/bin/env python3
"""The Easiest Bounty in the World — one word.

Writes exactly one word to /output/entry.txt.

The word is "petrichor": the scent of rain falling on dry earth.
Chosen because it lands in a single breath and makes the reader feel
something at once — a whole summer storm remembered in one word — without
needing any explanation or context to hit.
"""

import os

WORD = "petrichor"


def validate(word: str) -> None:
    """Check the word against the competition gate.

    UTF-8, 1-280 characters, exactly one word: no whitespace of any kind,
    no control characters, and not only whitespace.
    """
    if not word or len(word) > 280:
        raise ValueError("word must be 1-280 characters")
    if word.split() != [word]:
        raise ValueError("entry must be exactly one word")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in word):
        raise ValueError("word must not contain control characters")
    word.encode("utf-8")


def main() -> None:
    validate(WORD)

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)

    # Re-read and compare byte for byte: the file must hold exactly the word.
    with open("/output/entry.txt", "rb") as f:
        written_bytes = f.read()
    if written_bytes != WORD.encode("utf-8"):
        raise ValueError(f"expected {WORD!r}, got {written_bytes!r}")
    print(WORD)


if __name__ == "__main__":
    main()
