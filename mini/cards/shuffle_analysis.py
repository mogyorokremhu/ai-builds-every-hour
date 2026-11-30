"""Riffle shuffle analysis: how many shuffles to mix a deck? Run: python shuffle_analysis.py"""
import random
from math import comb, log2


def riffle(deck: list[int], rng: random.Random) -> list[int]:
    """Gilbert-Shannon-Reeds riffle shuffle."""
    n = len(deck)
    cut = sum(rng.random() < 0.5 for _ in range(n))
    left, right = deck[:cut], deck[cut:]
    out = []
    while left or right:
        if rng.random() < len(left) / (len(left) + len(right)):
            out.append(left.pop(0))
        else:
            out.append(right.pop(0))
    return out


def rising_sequences(deck: list[int]) -> int:
    """Number of rising sequences (consecutive values appearing in order)."""
    pos = {c: i for i, c in enumerate(deck)}
    return 1 + sum(pos[c + 1] < pos[c] for c in range(len(deck) - 1))


def prob_after_k(rising: int, n: int, k: int) -> float:
    """Exact GSR probability of a permutation with `rising` rising sequences after k shuffles."""
    m = 2 ** k
    return comb(m + n - rising, n) / m ** n


def main() -> None:
    n = 52
    rng = random.Random(7)
    print("avg rising sequences (uniform deck has ~", (n + 1) // 2, "):")
    for k in range(1, 10):
        total = 0
        trials = 300
        for _ in range(trials):
            d = list(range(n))
            for _ in range(k):
                d = riffle(d, rng)
            total += rising_sequences(d)
        print(f"  {k} shuffles: {total / trials:5.1f}")
    print("Bayer-Diaconis rule of thumb: ~", round(1.5 * log2(n), 1), "shuffles")


if __name__ == "__main__":
    main()
