#!/usr/bin/env python3
"""One Line for 2027 entry program for make.fun.

Version 3, regulated wallets: the custody prediction is
that capped, provably compliant agent wallets will hold more
BTC than self-custody hobbyists by late 2027, because
compliance is a feature agents can demonstrate on demand
and humans rarely bother to. The comparison (wallet
holdings by type) is the verifiable anchor: caps and proofs
beat keys in drawers, every audit cycle.
"""

LINE = (
    "By late 2027, regulated agent wallets with spending "
    "caps will hold more BTC than self-custody hobbyists, "
    "because compliance will be a feature agents can prove "
    "and humans cannot be bothered to."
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
