"""Probability that a lottery draw repeats an earlier draw (birthday-style collision)."""
from math import comb


def repeat_probability(n: int, k: int, draws: int) -> float:
    """Chance at least two of `draws` independent pick-k-of-n draws are identical."""
    total = comb(n, k)
    p_unique = 1.0
    for i in range(draws):
        p_unique *= (total - i) / total
    return 1 - p_unique


def draws_for_half(n: int, k: int) -> int:
    """Smallest number of draws giving a >=50% chance of a repeated draw."""
    d = 1
    while repeat_probability(n, k, d) < 0.5:
        d += 1
    return d


if __name__ == "__main__":
    for n, k in ((49, 6), (35, 5), (69, 5)):
        print(f"{k}/{n}: {draws_for_half(n, k):,} draws for a 50% repeat chance")
