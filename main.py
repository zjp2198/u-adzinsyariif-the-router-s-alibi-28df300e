#!/usr/bin/env python3
"""The Router's Alibi — make.fun entry.

Writes exactly one comedic line, in the voice of a WiFi router, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt), with no
trailing newline.

Pure Python 3 standard library, no network, fully deterministic.
"""

import os
import sys

LINE = "I dropped your call at the worst moment because, after three years, you still call me 'the router'. My name is Greg."


def main() -> None:
    # Gate: one line, 1-140 characters, not only whitespace.
    if not LINE or LINE != LINE.strip() or "\n" in LINE or "\r" in LINE:
        print("ERROR: line must be a single non-empty line", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(LINE) <= 140:
        print(
            f"ERROR: line must be 1-140 characters, got {len(LINE)}",
            file=sys.stderr,
        )
        sys.exit(1)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    # Read-back verification: fail loudly unless the file on disk is
    # exactly the intended line (no trailing newline).
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print(
            f"ERROR: entry.txt mismatch: expected {len(LINE)} chars, "
            f"got {len(written)} chars",
            file=sys.stderr,
        )
        sys.exit(1)
    print(LINE)


if __name__ == "__main__":
    main()
