"""Check whether a coin system is canonical (greedy change is always optimal)."""
from itertools import product


def greedy(coins: list[int], amount: int) -> int:
    """Number of coins the greedy algorithm uses."""
    n = 0
    for c in sorted(coins, reverse=True):
        n += amount // c
        amount %= c
    return n


def optimal(coins: list[int], limit: int) -> list[int]:
    """DP table of minimum coins for amounts 0..limit."""
    best = [0] + [10**9] * limit
    for a in range(1, limit + 1):
        for c in coins:
            if c <= a and best[a - c] + 1 < best[a]:
                best[a] = best[a - c] + 1
    return best


def first_counterexample(coins: list[int]) -> int | None:
    """Smallest amount where greedy is worse than optimal (checked up to 2*max+1)."""
    limit = 2 * max(coins) + 1
    best = optimal(coins, limit)
    for a in range(1, limit + 1):
        if greedy(coins, a) != best[a]:
            return a
    return None


def main() -> None:
    for system in ([1, 5, 10, 25], [1, 3, 4], [1, 5, 10, 20, 25], [1, 2, 5, 10, 20, 50]):
        bad = first_counterexample(system)
        print(system, "canonical" if bad is None else f"greedy fails at {bad}")


if __name__ == "__main__":
    main()
