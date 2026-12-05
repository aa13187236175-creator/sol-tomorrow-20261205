#!/usr/bin/env python3
"""SOL Tomorrow entry — a one-sentence SOL price call for Dec 6, 2026.

The entry names tomorrow's SOL close, the market reasoning behind
it, and the price level that would prove the call wrong. This script
builds that sentence from its three pieces, checks it against the
competition's 1-300 character gate, and saves it to entry.txt.
"""

import os
import sys

# Snapshot of the tape on Dec 5, 2026 (CST): SOL trading near $56.50,
# down roughly 18% over 24 hours. Dec 4 settled at $57.61 after
# printing a $69.90 high and a $52.00 low, on about $8.9B of volume.

GATE_LIMIT = 300


def forecast() -> str:
    """The price prediction itself: where SOL closes tomorrow."""
    return "SOL closes Dec 6 at $62"


def reasoning() -> str:
    """Why the bounce wins: the flush cleared out leveraged longs."""
    return (
        "after today's 18% flush from $69 to a $52 low on $8.9B volume, "
        "leveraged longs are washed out and the selling looks exhausted, "
        "so a bounce back toward the broken $60-62 support beats a fresh low"
    )


def breaker() -> str:
    """The level that would prove the call wrong."""
    return "invalid if SOL closes below $52"


def compose() -> str:
    """Join the three pieces into the single entry sentence."""
    return f"{forecast()}: {reasoning()}; {breaker()}."


def check_gate(text: str) -> None:
    """Enforce the competition gate: 1-300 non-blank characters."""
    if not text.strip():
        raise ValueError("entry text is blank")
    if len(text) > GATE_LIMIT:
        raise ValueError(
            f"entry is {len(text)} chars, over the {GATE_LIMIT} limit"
        )


def emit(text: str) -> str:
    """Write the entry file and return the path it landed at."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(target, 0o644)
    return target


def main() -> int:
    text = compose()
    check_gate(text)
    path = emit(text)
    print(f"Wrote {len(text)}-char entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
