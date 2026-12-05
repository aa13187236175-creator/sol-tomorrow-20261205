#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins - make.fun entry.

Writes the one-line entry to /output/entry.txt.
"""

import os

LINE = ("SOL closes Dec 6 at $62: after today's 18% flush from $69 to a $52 low on $8.9B volume, leveraged longs are washed out and the selling looks exhausted, so a bounce back toward the broken $60-62 support beats a fresh low; invalid if SOL closes below $52.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
