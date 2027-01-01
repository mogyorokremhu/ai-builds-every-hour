"""Chance of at least one tangle in a run of tricks, given a per-trick tangle probability.

Usage: python string_tangle_odds.py [p_per_trick] [tricks]
"""
import sys


def at_least_one(p: float, n: int) -> float:
    """P(>=1 tangle in n independent tricks)."""
    return 1 - (1 - p) ** n


def tricks_until_even_odds(p: float) -> int:
    """Smallest number of tricks where a tangle becomes at least 50% likely."""
    n = 1
    while at_least_one(p, n) < 0.5:
        n += 1
    return n


def main() -> None:
    a = sys.argv[1:]
    p = float(a[0]) if a else 0.03
    n = int(a[1]) if len(a) > 1 else 20
    print(f"P(tangle in {n} tricks) = {at_least_one(p, n):.3f}")
    print(f"50% point: {tricks_until_even_odds(p)} tricks")


if __name__ == "__main__":
    main()
