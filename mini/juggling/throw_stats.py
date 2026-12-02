"""Throw statistics for a siteswap: height histogram, average, max, hands busy.

Usage: python throw_stats.py 97531
"""
import sys
from collections import Counter

from siteswap import is_valid, parse


def stats(throws: list[int]) -> dict:
    """Return summary numbers for a throw sequence."""
    c = Counter(throws)
    return {
        "period": len(throws),
        "balls": sum(throws) / len(throws),
        "max": max(throws),
        "zeros": c[0],
        "histogram": dict(sorted(c.items())),
    }


if __name__ == "__main__":
    pat = sys.argv[1] if len(sys.argv) > 1 else "97531"
    t = parse(pat)
    if not is_valid(t):
        sys.exit(f"{pat} is not a valid siteswap")
    s = stats(t)
    print(f"period={s['period']} balls={s['balls']:g} max={s['max']} zeros={s['zeros']}")
    for h, n in s["histogram"].items():
        print(f"{h:>2} | {'#' * n} ({n})")
