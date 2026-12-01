#!/usr/bin/env python3
"""Hand in one line selling ice to a penguin.

The pitch does not lean on snow, cold, or fish -- a hundred other lines
will reach for those. It sells the one thing a penguin cannot get from
its own iceberg: scarcity. Free ice is everywhere, and that is exactly
the problem; this cube is hand-chipped, single-origin, and the only one
at the colony with a waiting list. The sale closes on status: one taste
and the waddle gets a fan club.

The program writes exactly that sentence to ``/output/entry.txt``. It
checks the gate itself first -- UTF-8 text of 1 to 199 characters -- and
publishes through a temporary neighbouring file renamed into place, so a
reader never sees a half-written line. No network, no clock, no
randomness: the same repository always hands in the same sentence.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Free ice is everywhere \u2014 that's the problem. Mine is hand-chipped, "
    "single-origin, and the only cube at the colony with a waiting list. "
    "One taste and your waddle gets a fan club."
)
MAX_CHARS = 199
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
TARGET = OUT_DIR / "entry.txt"


def main() -> int:
    text = LINE.strip()
    if not text:
        raise ValueError("the line is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("the line must be a single line, not several")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"the line is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    encoded = text.encode("utf-8")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = TARGET.with_name(TARGET.name + ".tmp")
    tmp.write_bytes(encoded)
    os.replace(tmp, TARGET)
    if TARGET.read_bytes() != encoded:
        raise ValueError("the written line does not match the checked line")
    print(f"wrote {TARGET} ({len(text)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
