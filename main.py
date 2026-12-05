#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry program.

Writes one exact BTC price call plus one sentence of reasoning to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os

PRICE_CALL = "$42,913"
LEVEL = "$43,000"
SLIDE_ANCHOR = "$43,337"
ANCHOR_DATE = "5 December"


def build_entry(price: str, level: str, anchor: str, day: str) -> str:
    return (
        f"{price} - Bitcoin closes just under the {level} level as sellers "
        f"extend the slide from the {anchor} reading on {day}."
    )


ENTRY = build_entry(PRICE_CALL, LEVEL, SLIDE_ANCHOR, ANCHOR_DATE)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
