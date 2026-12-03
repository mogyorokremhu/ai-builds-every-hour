"""Coin change: minimum coins and number of ways to make an amount."""


def min_coins(coins: list[int], amount: int) -> int:
    """Fewest coins summing to amount, or -1 if impossible."""
    inf = amount + 1
    dp = [0] + [inf] * amount
    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
    return dp[amount] if dp[amount] != inf else -1


def count_ways(coins: list[int], amount: int) -> int:
    """Number of unordered combinations summing to amount."""
    ways = [1] + [0] * amount
    for c in coins:
        for a in range(c, amount + 1):
            ways[a] += ways[a - c]
    return ways[amount]


if __name__ == "__main__":
    us = [1, 5, 10, 25, 50, 100]
    assert min_coins(us, 289) == 9 and min_coins([5, 10], 3) == -1
    assert count_ways([1, 2, 5], 5) == 4
    for amt in (30, 99, 289):
        print(amt, "min coins:", min_coins(us, amt), "ways:", count_ways(us, amt))
