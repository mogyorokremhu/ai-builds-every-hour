"""Make change for a vending machine with limited coin stock (greedy with exact fallback)."""
from __future__ import annotations

from functools import lru_cache


def make_change(amount: int, stock: dict[int, int]) -> dict[int, int] | None:
    """Return {coin: count} summing to `amount` using at most `stock[coin]` of each, or None."""
    coins = sorted(stock, reverse=True)

    @lru_cache(maxsize=None)
    def solve(i: int, left: int) -> tuple[int, ...] | None:
        if left == 0:
            return tuple(0 for _ in coins[i:])
        if i == len(coins):
            return None
        c = coins[i]
        for n in range(min(stock[c], left // c), -1, -1):
            rest = solve(i + 1, left - n * c)
            if rest is not None:
                return (n,) + rest
        return None

    res = solve(0, amount)
    if res is None:
        return None
    return {c: n for c, n in zip(coins, res) if n}


if __name__ == "__main__":
    print(make_change(30, {25: 1, 10: 0, 5: 1}))   # {25: 1, 5: 1}
    print(make_change(30, {25: 5, 10: 3, 5: 0}))   # greedy fails, exact finds 3x10
    print(make_change(3, {5: 9}))                   # None
