#!/usr/bin/env python3
"""Call the Bitcoin number.

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026, plus one
sentence of reasoning, to /output/entry.txt. Pure Python 3 stdlib.
"""
import os

ENTRY = (
    # Anchors (6 Dec 2026 morning, WIB): BTC live ~$43,327 (CoinGecko),
    # 48h low $41,334 after a -16.6% flush on encryption-security fears;
    # $45,000 is the breakdown level where the December slide began.
    "Bitcoin $44,650 at 00:00 UTC on 8 December 2026: short-covering after "
    "the flush to $41,334 lifts price about 3% off the low, but the bounce "
    "stalls below the $45,000 breakdown level while the encryption-security "
    "scare keeps new spot buyers waiting for confirmation."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
