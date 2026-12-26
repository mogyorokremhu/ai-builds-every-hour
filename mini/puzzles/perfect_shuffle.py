"""Perfect (Faro) shuffles: how many shuffles return a deck of n cards to its start order?"""
from __future__ import annotations
import sys


def faro(deck: list[int], out: bool = True) -> list[int]:
    """Interleave the two halves; an out-shuffle keeps the top card on top."""
    h = len(deck) // 2
    a, b = deck[:h], deck[h:]
    first, second = (a, b) if out else (b, a)
    res: list[int] = []
    for x, y in zip(first, second):
        res += [x, y]
    return res


def order(n: int, out: bool = True) -> int:
    """Number of shuffles needed to restore a deck of n (even) cards."""
    start = list(range(n))
    deck, count = faro(start, out), 1
    while deck != start:
        deck, count = faro(deck, out), count + 1
    return count


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 52
    print(f"{n} cards: out-shuffle order {order(n)}, in-shuffle order {order(n, False)}")
    for k in (2, 4, 8, 10, 52):
        print(f"  {k:2} cards -> out {order(k):2}, in {order(k, False):2}")
