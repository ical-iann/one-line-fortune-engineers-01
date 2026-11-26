#!/usr/bin/env python3
"""Fortune Cookie Funnies for Engineers — one-line fortune for a software engineer.

Writes a single fortune-cookie line (<=120 chars) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Deterministic: no network, no randomness, same bytes every run.
"""

import os
import sys

FORTUNE = "A mysterious stranger will ship your code to production on Friday. That stranger is you."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORTUNE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
