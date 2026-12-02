"""Check whether a siteswap is a cascade/fountain and list its throw heights.

Usage: python cascade_check.py 3 | 441 | 531
Odd-ball-count patterns with all-equal odd throws are cascades; all-equal even are fountains.
"""
import sys

from siteswap import parse, is_valid


def classify(throws: list[int]) -> str:
    """Return 'cascade', 'fountain' or 'mixed' for a valid siteswap."""
    if len(set(throws)) == 1:
        return "cascade" if throws[0] % 2 else "fountain"
    return "mixed"


def main() -> None:
    s = sys.argv[1] if len(sys.argv) > 1 else "531"
    throws = parse(s)
    if not is_valid(throws):
        print(f"{s}: invalid siteswap")
        return
    print(f"{s}: {classify(throws)}, balls={sum(throws) // len(throws)}, period={len(throws)}")


if __name__ == "__main__":
    main()
