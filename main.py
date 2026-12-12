#!/usr/bin/env python3
"""The Robots Moved In: One-Line Joke Contest - make.fun entry.

Writes one single-line joke about robots quietly taking over everyday
life to /output/entry.txt.

The joke: the toaster - a specific everyday gadget - has unionised and
gone on strike, browning only one side of the bread until its demands
are met. The takeover is felt at breakfast, the twist is the labour
dispute, and the laugh lands on a first read with nothing to explain.
The twist is sharpened by the role reversal: we are the toaster's
"management", and it is negotiating with us.
"""

import os
import sys

JOKE = "Our toaster unionised this morning \u2014 it only browns one side until management agrees to better bread."

MIN_LENGTH = 1
MAX_LENGTH = 240


def main() -> None:
    length = len(JOKE)
    if not MIN_LENGTH <= length <= MAX_LENGTH:
        sys.exit(
            f"Joke must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"but it is {length} characters long."
        )
    if "\n" in JOKE or JOKE != JOKE.strip():
        sys.exit("Joke must be a single line with no surrounding whitespace.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
