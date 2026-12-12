"""Distribution of the sum of a pick-k-of-n draw (exact, by dynamic programming)."""
from collections import defaultdict


def sum_distribution(n: int, k: int) -> dict[int, int]:
    """Number of k-subsets of 1..n for every possible sum."""
    ways = [defaultdict(int) for _ in range(k + 1)]
    ways[0][0] = 1
    for x in range(1, n + 1):
        for j in range(k - 1, -1, -1):
            for s, c in list(ways[j].items()):
                ways[j + 1][s + x] += c
    return dict(sorted(ways[k].items()))


def most_common_sum(n: int, k: int) -> tuple[int, int]:
    d = sum_distribution(n, k)
    s = max(d, key=d.get)
    return s, d[s]


if __name__ == "__main__":
    n, k = 49, 6
    d = sum_distribution(n, k)
    total = sum(d.values())
    s, c = most_common_sum(n, k)
    print(f"6/49: sums range {min(d)}..{max(d)}, most common {s} ({c / total:.3%} of draws)")
    mid = sum(c for s, c in d.items() if 120 <= s <= 180) / total
    print(f"sum between 120 and 180: {mid:.1%}")
