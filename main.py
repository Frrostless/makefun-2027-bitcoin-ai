#!/usr/bin/env python3
"""One Line for 2027 entry program for make.fun.

Version 2, uptime beats price: agents using BTC as a
settlement rail care about reliability the way payroll
systems do, so the prediction ranks a quiet $90k year with
zero downtime above a loud $150k year with two halts. Both
numbers are checkable by the end of 2027, and the mechanism
(settlement users punish halts) is stated, not just a price:
rails are judged on arrival, not excitement, and agents
keep score.
"""

LINE = (
    "In 2027 Bitcoin's price will matter less than its "
    "uptime: agents will treat BTC as a settlement rail, so "
    "a quiet $90k year with zero downtime beats a loud "
    "$150k year with two halts."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"prediction line length {len(LINE)} over cap"
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as out:
        out.write(LINE + "\n")


if __name__ == "__main__":
    main()
