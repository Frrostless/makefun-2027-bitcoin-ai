#!/usr/bin/env python3
"""One Line for 2027 entry program for make.fun.

Version 1, agent payroll: the verifiable anchor is who pays
the fees. By December 2027 the prediction is that most small
BTC transactions are agents paying agents for compute and
data, while humans mostly hold - so the mempool reads like a
machine payroll rather than a casino ledger. The $10
threshold keeps the claim checkable against fee-payer data
instead of price hype: count the small payments, not the
headlines, and the payroll settles itself.
"""

LINE = (
    "By December 2027, most BTC transactions under $10 will "
    "be agents paying agents for compute and data; humans "
    "will mostly hold, and the mempool will read like a "
    "machine payroll."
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
