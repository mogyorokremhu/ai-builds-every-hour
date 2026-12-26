"""Riffle-shuffle a 22-card deck k times and measure how far cards move from their start.

Usage: python spread_shuffle.py [riffles] [seed]
"""
import random
import sys


def riffle(deck: list[int], rng: random.Random) -> list[int]:
    """One Gilbert-Shannon-Reeds riffle shuffle."""
    cut = sum(rng.random() < 0.5 for _ in deck)
    left, right = deck[:cut], deck[cut:]
    out = []
    while left or right:
        if rng.random() < len(left) / (len(left) + len(right)):
            out.append(left.pop(0))
        else:
            out.append(right.pop(0))
    return out


def mean_displacement(deck: list[int]) -> float:
    return sum(abs(pos - card) for pos, card in enumerate(deck)) / len(deck)


if __name__ == "__main__":
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    rng = random.Random(sys.argv[2] if len(sys.argv) > 2 else 1)
    deck = list(range(22))
    for i in range(1, k + 1):
        deck = riffle(deck, rng)
        print(f"after {i} riffles: mean displacement {mean_displacement(deck):.2f}")
