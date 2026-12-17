#!/usr/bin/env python3
"""Write one smart-fridge group-chat message to /output/entry.txt."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 180

SENTENCE = (
    "Family chat: 2 AM, fourth opening — he's back in socks, asking my "
    "expired yogurt and three pickles to vote him into a better life."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= MAX_CHARS, len(SENTENCE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
