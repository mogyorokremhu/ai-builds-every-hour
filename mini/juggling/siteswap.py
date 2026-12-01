"""Siteswap validator: checks a juggling pattern and reports balls and period.

Usage: python siteswap.py 531 441 3 52 
"""
import sys


def parse(pattern: str) -> list[int]:
    """Parse a vanilla siteswap such as '531' (digits, a=10, b=11, ...)."""
    out = []
    for ch in pattern.lower():
        if ch.isdigit():
            out.append(int(ch))
        elif "a" <= ch <= "z":
            out.append(ord(ch) - ord("a") + 10)
        else:
            raise ValueError(f"bad character {ch!r}")
    if not out:
        raise ValueError("empty pattern")
    return out


def is_valid(throws: list[int]) -> bool:
    """A pattern is valid iff (i + t_i) mod n is a permutation of 0..n-1."""
    n = len(throws)
    return len({(i + t) % n for i, t in enumerate(throws)}) == n


def balls(throws: list[int]) -> int:
    """Number of balls is the average throw height."""
    return sum(throws) // len(throws)


def main(args: list[str]) -> None:
    for p in args or ["3", "441", "531", "52", "432", "51"]:
        try:
            t = parse(p)
        except ValueError as e:
            print(f"{p}: {e}")
            continue
        if is_valid(t) and sum(t) % len(t) == 0:
            print(f"{p}: valid, {balls(t)} balls, period {len(t)}")
        else:
            print(f"{p}: NOT valid (two balls would land together)")


if __name__ == "__main__":
    main(sys.argv[1:])
