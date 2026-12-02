"""Time-reverse a siteswap and report whether it is its own mirror.

Usage: python mirror_pattern.py 531
"""
import sys

from siteswap import is_valid, parse


def reverse_pattern(throws: list[int]) -> list[int]:
    """Reverse the throw order (a time-reversed siteswap is not always valid)."""
    return throws[::-1]


def canonical(throws: list[int]) -> tuple[int, ...]:
    """Largest rotation, so rotations compare equal."""
    n = len(throws)
    t = tuple(throws)
    return max(t[i:] + t[:i] for i in range(n))


if __name__ == "__main__":
    pat = sys.argv[1] if len(sys.argv) > 1 else "531"
    t = parse(pat)
    r = reverse_pattern(t)
    print("pattern :", pat, "valid" if is_valid(t) else "INVALID")
    print("reversed:", "".join(map(str, r)), "valid" if is_valid(r) else "INVALID")
    print("self-mirror:", canonical(t) == canonical(r))
