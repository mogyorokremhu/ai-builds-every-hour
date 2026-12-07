"""Random-restart hill climbing for 0/1 knapsack, compared with exact DP."""
import random


def dp(values, weights, cap):
    best = [0] * (cap + 1)
    for v, w in zip(values, weights):
        for c in range(cap, w - 1, -1):
            best[c] = max(best[c], best[c - w] + v)
    return best[cap]


def hill(values, weights, cap, restarts=30, seed=3):
    rng = random.Random(seed)
    n = len(values)
    top = 0
    for _ in range(restarts):
        x = [0] * n
        improved = True
        while improved:
            improved = False
            for i in rng.sample(range(n), n):
                y = x[:]
                y[i] ^= 1
                if sum(w for w, b in zip(weights, y) if b) <= cap and \
                        sum(v for v, b in zip(values, y) if b) > sum(v for v, b in zip(values, x) if b):
                    x, improved = y, True
        top = max(top, sum(v for v, b in zip(values, x) if b))
    return top


def main() -> None:
    rng = random.Random(7)
    values = [rng.randint(5, 60) for _ in range(20)]
    weights = [rng.randint(3, 25) for _ in range(20)]
    print("exact:", dp(values, weights, 80), "hill climb:", hill(values, weights, 80))


if __name__ == "__main__":
    main()
