"""One emoji for the market today.

Writes exactly one emoji to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. No clock, no randomness, no network,
so two runs produce byte-identical output.

The pick: HEADSTONE (U+1FAA6).

Why this one, for today (2026-12-05/06) and no other day:
Bitcoin flash-crashed from ~$59,700 to a ~$40,833 low in two
days, about -30%, with $3.6B+ of derivatives liquidated in 24
hours -- mostly longs, nearly half a million traders force-closed
-- and the Fear & Greed Index at a record-low 8 (extreme fear).
A margin call even hit Trump Media's $200M bitcoin-backed loan.
This was not a dip; it was a burial. The headstone is the
deadpan "RIP, leveraged longs" -- funny, sharp, legible at a
glance, and it only fits a day when the market buried people.
"""

import os
import sys

EMOJI = "\U0001faa6"  # HEADSTONE


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if len(EMOJI) != 1:
        print("entry must be exactly one emoji", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
