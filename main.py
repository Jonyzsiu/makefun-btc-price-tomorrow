#!/usr/bin/env python3
"""Bitcoin price call for tomorrow: one number, one reason.

Fresh design: anchor on this morning's trading range and the
December 5 low, then project a partial recovery of the drop from
that low back to the morning midpoint. Deterministic, stdlib only,
no network, no randomness.
"""

import os

MORNING_LOW = 43100      # this morning's range, USD
MORNING_HIGH = 43500
DEC5_LOW = 40800         # December 5 low, USD
RECOVERY = 0.38          # share of the low-to-midpoint move reclaimed
# A stronger reclaim: the morning range held on the second test, so
# shorts pressed at the low are forced to cover into the next shelf.


def build_call() -> str:
    morning_mid = (MORNING_LOW + MORNING_HIGH) // 2
    bounce = round((morning_mid - DEC5_LOW) * RECOVERY)
    price = morning_mid + bounce
    return (
        f"Bitcoin closes tomorrow at ${price:,}, as dip-buyers defend "
        "the December 5 low and a reclaim of the morning's resistance "
        "level forces shorts pressed at that low to cover into the "
        "next supply shelf."
    )


def main() -> None:
    text = build_call()
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
