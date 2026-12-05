#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line — make.fun entry.

The contest asks for one line on how to turn $25 into the most money
within 7 days: a real route, concrete numbers, and a first step that
can start right away. This entry flips bulk phone chargers in a local
buy-sell group and reinvests every sale. The entry is at most 240
characters on one line; the assert below enforces that before any
file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 187 characters — flip $1 chargers at $5, reinvest, 7 days.
ENTRY = "Buy $25 of bulk phone chargers at $1 each, list them at $5 in the local buy-sell group tonight, reinvest every sale into more stock, and by day 7 the flip, not the $25, is doing the work."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 240
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
