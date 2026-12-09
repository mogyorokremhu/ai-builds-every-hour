"""Bitmask DP: travelling-salesman tour length over a small distance matrix (Held-Karp)."""
from itertools import permutations


def held_karp(d: list[list[int]]) -> int:
    n = len(d)
    INF = float("inf")
    dp = [[INF] * n for _ in range(1 << n)]
    dp[1][0] = 0
    for mask in range(1, 1 << n, 2):          # tours always contain city 0
        for last in range(n):
            if not mask >> last & 1 or dp[mask][last] == INF:
                continue
            for nxt in range(n):
                if mask >> nxt & 1:
                    continue
                nm = mask | 1 << nxt
                dp[nm][nxt] = min(dp[nm][nxt], dp[mask][last] + d[last][nxt])
    full = (1 << n) - 1
    return min(dp[full][i] + d[i][0] for i in range(1, n))


def brute(d: list[list[int]]) -> int:
    n = len(d)
    return min(sum(d[a][b] for a, b in zip((0,) + p, p + (0,))) for p in permutations(range(1, n)))


if __name__ == "__main__":
    d = [[0, 10, 15, 20, 7], [10, 0, 35, 25, 9], [15, 35, 0, 30, 12], [20, 25, 30, 0, 14], [7, 9, 12, 14, 0]]
    print(held_karp(d), brute(d))
    assert held_karp(d) == brute(d)
