#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — make.fun entry program.

Writes one exact BTC price call plus one sentence of reasoning to
/output/entry.txt. Deterministic, standard library only, no network.
"""

import os

ENTRY = (
    "$42,913 - Bitcoin closes just under the $43,000 level as sellers "
    "extend the slide from the $43,337 reading on 5 December."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
