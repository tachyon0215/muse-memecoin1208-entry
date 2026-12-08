#!/usr/bin/env python3
"""Write the One-Line Memecoin Pitch entry to entry.txt.

The line pitches $LEFTOVERS, a memecoin that does not exist: the
name and the pitch need each other, because only leftovers gain
value in a fridge and are sworn to taste better on day two.
"""
import os
from pathlib import Path

# The pitch line itself: one sentence, coin name first, nothing else.
TEXT_BODY = "$LEFTOVERS — yesterday's dinner, tokenised: it only gains value in the fridge, and everyone swears it's better on day two."
TEXT = TEXT_BODY + "\n"
MAX_CHARS = 160
COIN_NAME = "$LEFTOVERS"

def check(body: str) -> None:
    """Fail locally if the line stops fitting the gate or the brief."""
    if not (1 <= len(body) <= MAX_CHARS):
        raise ValueError("entry length out of range")
    if body != body.strip() or "\n" in body:
        raise ValueError("entry must be one clean line")
    if not body.startswith(COIN_NAME):
        raise ValueError("entry must open with the coin name")
    if body.count(".") != 1 or not body.endswith("."):
        raise ValueError("entry must be exactly one sentence")

def main() -> None:
    # Validate first, then write the exact bytes (UTF-8, trailing newline).
    check(TEXT_BODY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))

if __name__ == "__main__":
    main()
