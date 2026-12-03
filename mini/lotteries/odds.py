"""Jackpot odds and match-count probabilities for pick-k-of-n lotteries."""
from math import comb


def jackpot_odds(n: int, k: int) -> int:
    """Number of tickets for one in 'odds' chance of the jackpot."""
    return comb(n, k)


def match_probability(n: int, k: int, m: int) -> float:
    """Probability of matching exactly m of k numbers (hypergeometric)."""
    return comb(k, m) * comb(n - k, k - m) / comb(n, k)


if __name__ == "__main__":
    n, k = 49, 6
    print(f"6/49 jackpot: 1 in {jackpot_odds(n, k):,}")
    for m in range(k + 1):
        print(f"match {m}: {match_probability(n, k, m):.6f}")
