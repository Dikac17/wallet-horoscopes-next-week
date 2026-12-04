#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week - make.fun entry.

Writes one line - next week's horoscope for a crypto wallet - to
/output/entry.txt, with no trailing newline. Deterministic, stdlib only.
"""

import os

HOROSCOPE = (
    "Your horoscope for next week: an airdrop worth less than its gas, "
    "a chart checked at 3am, zero lessons learned."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
