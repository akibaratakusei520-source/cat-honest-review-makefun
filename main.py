#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes the cat's one-line honest review of its human to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
The line is a single sentence, 118 characters, no trailing newline.
"""

import os

ENTRY = (
    "Five stars: warm laptop, prompt room service \u2014 but the human "
    "locks doors, acts shocked by my 3am concert outside them."
)


def main() -> None:
    # Self-check against the gate: UTF-8 text, 1 to 120 characters,
    # a single line, not only white space.
    assert 1 <= len(ENTRY) <= 120, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY and ENTRY.strip(), "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
