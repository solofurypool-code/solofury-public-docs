#!/usr/bin/env python3
"""Recompute the pool fee of every block in SoloFury's public list.

Usage:  python3 check-blocks.py [file.json]
Without a file it downloads https://solofury.com/blocks/solofury-blocks.json
It checks the arithmetic of the list, not the blockchain.
"""
import json
import sys
import urllib.request
from collections import Counter
from decimal import ROUND_DOWN, Decimal

URL = "https://solofury.com/blocks/solofury-blocks.json"


def load():
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            return json.load(f, parse_float=Decimal)
    req = urllib.request.Request(URL, headers={"User-Agent": "solofury-check-blocks"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"), parse_float=Decimal)


def expected_fee(block):
    # eCash has 2 decimals, the other coins 8
    unit = Decimal("0.01") if block["coin"] == "XEC" else Decimal("0.00000001")
    total = Decimal(block["to_miner"]) + Decimal(block["pool_fee"])
    return (total * Decimal(block["fee_rate"])).quantize(unit, rounding=ROUND_DOWN), unit


def main():
    data = load()
    count, wrong = Counter(), []
    for b in data["blocks"]:
        fee, unit = expected_fee(b)
        count[b["coin"]] += 1
        if abs(fee - Decimal(b["pool_fee"])) > unit:
            wrong.append(f'{b["coin"]} {b["height"]}: fee {b["pool_fee"]}, expected {fee}')
    print(f'List of {data["generated_utc"]}: {sum(count.values())} blocks')
    for coin, n in count.most_common():
        print(f"  {coin:<5} {n}")
    print(f"Fee as declared: {sum(count.values()) - len(wrong)}, different: {len(wrong)}")
    for line in wrong:
        print("  " + line)
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
