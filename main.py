#!/usr/bin/env python3
"""One-line pitch: selling ice to a penguin.

The joke only works if the salesman never mentions cold. The bird is
surrounded by ice already; what it lacks is prestige. So the pitch
rebrands the product as a limited-edition iceberg, hand-chipped by a
glacier, and promises a social reward: a colony that assumes the
buyer keeps a butler.

Running this module writes the pitch, with no trailing newline, to
/output/entry.txt. Nothing is printed. The text is fixed: same bytes
on every run, no randomness, no input, stdlib only.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# The pitch, kept as two fragments so each half reads on its own:
# first the product rebrand, then the social payoff.
_REBRAND = (
    "This isn't ice \u2014 it's a limited-edition iceberg, "
    "hand-chipped by a glacier."
)
_PAYOFF = (
    "One cube in your drink and the whole colony will think "
    "you hired a butler."
)

LINE = _REBRAND + " " + _PAYOFF

MAX_LINE_CHARS = 199


def check_line(text: str) -> None:
    """Refuse to emit anything the one-line gate would reject."""
    if not text or text != text.strip():
        raise SystemExit("entry line is blank or padded")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > MAX_LINE_CHARS:
        raise SystemExit(
            f"entry line is {len(text)} chars; cap is {MAX_LINE_CHARS}"
        )


def emit() -> None:
    check_line(LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    payload = LINE.encode("utf-8")
    OUTPUT_PATH.write_bytes(payload)
    # Drift guard: what landed on disk must be exactly the intended
    # bytes. A mismatch means something rewrote the file under us, and
    # a loud failure beats a silently wrong entry.
    if OUTPUT_PATH.read_bytes() != payload:
        raise SystemExit("written entry.txt does not match the pitch line")


if __name__ == "__main__":
    emit()
