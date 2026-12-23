"""Pay an amount using the fewest distinct coin denominations."""
from itertools import combinations


def min_coins(coins: list[int], amount: int) -> int:
    inf = amount + 1
    dp = [0] + [inf] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
    return dp[amount] if dp[amount] != inf else -1


def fewest_types(coins: list[int], amount: int) -> list[int] | None:
    """Smallest subset of denominations that can pay `amount` exactly (None if impossible)."""
    for k in range(1, len(coins) + 1):
        for sub in combinations(sorted(coins), k):
            if min_coins(list(sub), amount) != -1:
                return list(sub)
    return None


if __name__ == "__main__":
    us = [1, 5, 10, 25, 50, 100]
    assert fewest_types(us, 50) == [1]
    assert fewest_types([5, 10, 25], 35) == [5]
    assert fewest_types([4, 6], 10) == [4, 6]
    assert fewest_types([2, 5], 3) is None
    for amt in (30, 75, 99):
        print(amt, "->", fewest_types(us, amt))
