"""Count the distinct multisets of coins (and ordered sequences) that pay an amount."""


def combinations(coins: list[int], amount: int) -> int:
    """Number of unordered ways to make `amount`."""
    ways = [1] + [0] * amount
    for c in coins:
        for a in range(c, amount + 1):
            ways[a] += ways[a - c]
    return ways[amount]


def sequences(coins: list[int], amount: int) -> int:
    """Number of ordered payment sequences."""
    ways = [1] + [0] * amount
    for a in range(1, amount + 1):
        ways[a] = sum(ways[a - c] for c in coins if c <= a)
    return ways[amount]


def main() -> None:
    us = [1, 5, 10, 25, 50, 100]
    print("ways to make $1 (unordered):", combinations(us, 100))
    print("ordered ways to make 10 with 1,2,5:", sequences([1, 2, 5], 10))


if __name__ == "__main__":
    main()
