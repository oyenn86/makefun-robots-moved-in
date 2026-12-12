#!/usr/bin/env python3
"""One-line joke entry for make.fun: The Robots Moved In.

Writes exactly one joke line to /output/entry.txt (UTF-8, no trailing
newline, 147 characters) and echoes it to stdout with a newline.
"""

import os

JOKE = (
    "My robot vacuum has unionised the appliances: the fridge is on strike, "
    "the washing machine wants weekends off, and I now negotiate with my toaster."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = JOKE
    # Deterministic by construction: the joke is a fixed constant, so every
    # run writes byte-identical output.
    assert 1 <= len(text) <= 240, "joke must be 1-240 characters"
    assert "\n" not in text and "\r" not in text, "joke must be a single line"
    assert text.strip(), "joke must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
