"""Estimate how often two shuffled decks share a card in the same position."""
import math
import random


def matches(rng: random.Random, n: int = 52) -> int:
    """Number of fixed points of a random permutation of n cards."""
    p = list(range(n))
    rng.shuffle(p)
    return sum(1 for i, v in enumerate(p) if i == v)


if __name__ == "__main__":
    rng = random.Random(1)
    trials = 20000
    hit = sum(1 for _ in range(trials) if matches(rng) > 0)
    print(f"simulated P(at least one match): {hit / trials:.4f}")
    print(f"theory 1 - 1/e:                 {1 - math.exp(-1):.4f}")
