#!/usr/bin/env python3
"""Write one line selling ice to a penguin to /output/entry.txt.

Stdlib only, no network. The chosen line is the winner of an internal
scoring pass over 12 candidates (see README.md for the full table).
"""

import os

# Winner: biggest laugh (absurd "penguins need a dance floor" image with a
# deadpan tonnage turn), a reason the penguin wants it (Saturday's party),
# no snow/cold/fish material, and a clean setup -> sharp turn in one line.
LINE = (
    "Saturday's the colony's biggest night and you've got no dance floor. "
    "I'm selling forty tons of one."
)

OUT_PATH = "/output/entry.txt"


def main() -> None:
    # Guard the hard constraints before writing.
    assert 1 <= len(LINE) <= 199, f"length {len(LINE)} out of range"
    assert LINE.strip(), "line is whitespace-only"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)  # exactly the text, no trailing newline/explanation


if __name__ == "__main__":
    main()