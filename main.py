#!/usr/bin/env python3
"""Sell ice to a penguin, in one line.

The penguin already has ice, so the pitch never sells coldness: it
sells status. A confident salesman insists this is not ice at all but
a limited-edition iceberg, hand-chipped by a glacier, and the payoff
is social: one cube in the penguin's drink and the whole colony will
think it hired a butler. Pure stdlib, deterministic: the same line,
byte for byte, every run.

Writes the single pitch line to /output/entry.txt (no trailing
newline, so the file holds exactly the line the judge reads).
"""

import os

PITCH = (
    "This isn't ice \u2014 it's a limited-edition iceberg, hand-chipped by a glacier. "
    "One cube in your drink and the whole colony will think you hired a butler."
)


def main() -> None:
    # Self-check the gate before writing: the sealed scorer refuses
    # anything outside 1-199 characters, so fail loudly here instead
    # of silently handing the judge an invalid entry.
    if not 1 <= len(PITCH) <= 199:
        raise SystemExit(f"pitch is {len(PITCH)} chars, outside the 1-199 gate")
    if not PITCH.strip() or "\n" in PITCH:
        raise SystemExit("pitch must be a single non-blank line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
