"""Count patterns: list all valid siteswaps of a given period and ball count.

Usage: python ball_count.py PERIOD BALLS [MAXTHROW]
"""
import sys
from itertools import product

from siteswap import is_valid


def patterns(period: int, balls: int, max_throw: int = 9) -> list[str]:
    """Return canonical (lexicographically largest rotation) valid siteswaps."""
    out = set()
    for t in product(range(max_throw + 1), repeat=period):
        if sum(t) != balls * period or not is_valid(list(t)):
            continue
        rots = [t[i:] + t[:i] for i in range(period)]
        out.add("".join(map(str, max(rots))))
    return sorted(out)


if __name__ == "__main__":
    p = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    b = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    m = int(sys.argv[3]) if len(sys.argv) > 3 else 9
    res = patterns(p, b, m)
    print(f"{len(res)} patterns:", " ".join(res))
