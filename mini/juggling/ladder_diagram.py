"""Ladder diagram: text timeline showing which beat each throw lands on.

Usage: python ladder_diagram.py 531 [beats]
"""
import sys

from siteswap import parse, is_valid


def ladder(throws: list[int], beats: int = 12) -> str:
    n = len(throws)
    lines = ["beat  throw  lands"]
    for b in range(beats):
        t = throws[b % n]
        hand = "R" if b % 2 == 0 else "L"
        lands = b + t
        note = "(hold)" if t == 0 else f"-> beat {lands} ({'R' if lands % 2 == 0 else 'L'})"
        lines.append(f"{b:>4}  {hand}{t:<4}  {note}")
    return "\n".join(lines)


if __name__ == "__main__":
    pat = sys.argv[1] if len(sys.argv) > 1 else "531"
    nb = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    th = parse(pat)
    if not is_valid(th):
        sys.exit(f"{pat} is not a valid siteswap")
    print(ladder(th, nb))
