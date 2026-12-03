"""Frobenius (coin) problem: largest amount not payable with given coin values."""
from math import gcd
from functools import reduce


def frobenius(coins: list[int]) -> int:
    """Largest unreachable amount, or -1 if every amount is reachable; coins must be coprime."""
    if reduce(gcd, coins) != 1:
        raise ValueError("coins must be coprime")
    if 1 in coins:
        return -1
    limit = min(coins) * max(coins)
    reach = [True] + [False] * limit
    for a in range(1, limit + 1):
        reach[a] = any(a >= c and reach[a - c] for c in coins)
    return max((a for a in range(limit + 1) if not reach[a]), default=-1)


if __name__ == "__main__":
    assert frobenius([3, 5]) == 3 * 5 - 3 - 5 == 7
    assert frobenius([6, 9, 20]) == 43  # McNugget numbers
    assert frobenius([2, 3]) == 1
    for cs in ([4, 7], [5, 8, 11], [6, 9, 20]):
        print(cs, "->", frobenius(cs))
