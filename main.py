#!/usr/bin/env python3
"""Write one smart-fridge group-chat message to /output/entry.txt."""

import os

SENTENCE = (
    "Family update: 2 AM, fourth opening, he's staring into my cold glow "
    "again—and no, that lone cheese slice still won't fix his life."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        pass
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
