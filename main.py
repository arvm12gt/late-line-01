#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry (program/v1).

Writes one short line to /output/entry.txt: the funniest excuse for
being late to work. Deterministic: the same line on every run.

The line is a three-beat escalation ending on a result:
  1. Setup:      Dave from flat 4 took my car to jump-start his van.
  2. Escalation: then drove it to the airport.
  3. Result:     so I arrived in his van and my car is in departures.

Named person (Dave) + specific number (flat 4) + concrete objects
(car, van, airport). Deadpan, single sentence, no apology register.
"""

import os
import sys

LINE = (
    "Dave from flat 4 took my car to jump-start his van, "
    "then drove it to the airport, "
    "so I arrived in his van and my car is in departures."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the house gate: UTF-8 text, 1-140 chars, not only whitespace."""
    if not line or line != line.strip():
        raise ValueError("line must be non-empty with no surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("line must be a single sentence")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(f"line is {len(line)} chars, must be {MIN_CHARS}-{MAX_CHARS}")


def main() -> int:
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write exactly the line, no trailing newline: the gate counts characters.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Post-write check: re-read and confirm the file is byte-exact.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        raise RuntimeError("written output does not match the line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
