"""Bulgarian solitaire: take one card from every pile and form a new pile; find the cycle."""
from __future__ import annotations
import sys


def step(piles: list[int]) -> list[int]:
    """One move: remove a card from each pile, add a pile of that many cards."""
    new = [p - 1 for p in piles if p > 1] + [len(piles)]
    return sorted(new, reverse=True)


def run(piles: list[int]) -> tuple[list[list[int]], int]:
    """Iterate until a state repeats; returns (history, index where the cycle starts)."""
    seen: dict[tuple[int, ...], int] = {}
    hist: list[list[int]] = []
    cur = sorted(piles, reverse=True)
    while tuple(cur) not in seen:
        seen[tuple(cur)] = len(hist)
        hist.append(cur)
        cur = step(cur)
    return hist, seen[tuple(cur)]


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    hist, start = run([n])
    for i, h in enumerate(hist):
        print(f"{i:2}{'*' if i >= start else ' '} {h}")
    print(f"{n} cards: cycle length {len(hist) - start} (triangular numbers always reach (n..2,1))")
