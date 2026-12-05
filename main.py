#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins - make.fun entry.

Builds a one-line Solana price call for tomorrow (Dec 6, 2026) from
three named parts - the call, the market thesis and the invalidation
level - validates it against the competition gate (1-300 characters),
and writes it to /output/entry.txt.
"""

import os
import sys

# Live market facts checked on Dec 5, 2026 (all times CST):
#   SOL ~$56.50, down ~18% in 24h; Dec 4 close $57.61 after a $69.90
#   high and a $52.00 intraday low; 24h volume ~$8.9B.
CALL = "SOL closes Dec 6 at $62"

THESIS = (
    "after today's 18% flush from $69 to a $52 low on $8.9B volume, "
    "leveraged longs are washed out and the selling looks exhausted, "
    "so a bounce back toward the broken $60-62 support beats a fresh low"
)

INVALIDATION = "invalid if SOL closes below $52"

MAX_CHARS = 300


def build_line() -> str:
    """Assemble the entry line: call, thesis, then invalidation."""
    parts = [CALL, THESIS, INVALIDATION]
    line = ": ".join([parts[0], parts[1]]) + "; " + parts[2] + "."
    return line


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_CHARS} limit"
        )


def main() -> int:
    line = build_line()
    validate(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)
    print(f"Wrote {len(line)}-char entry to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
