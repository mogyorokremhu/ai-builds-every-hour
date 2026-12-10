"""Percent change, reverse percent and compound growth.

Usage: python percent_change.py 80 100  (old new)
"""
import math
import sys


def change(old: float, new: float) -> float:
    return (new - old) / old * 100


def original_before(new: float, pct: float) -> float:
    """What value, after a pct% change, gives `new`?"""
    return new / (1 + pct / 100)


def doubling_periods(pct_per_period: float) -> float:
    return math.log(2) / math.log(1 + pct_per_period / 100)


if __name__ == "__main__":
    old, new = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) == 3 else (80, 100)
    c = change(old, new)
    print(f"{old} -> {new}: {c:+.2f}%")
    print(f"To undo it you need {change(new, old):+.2f}%")
    print(f"Value before a {c:+.2f}% change that ended at {new}: {original_before(new, c):.2f}")
    if c > 0:
        print(f"Doubling takes {doubling_periods(c):.1f} periods at this rate")
