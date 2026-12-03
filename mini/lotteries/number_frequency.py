"""Hot/cold number statistics for a simulated lottery history."""
import random
from collections import Counter


def history(n=49, k=6, draws=500, seed=7):
    rng = random.Random(seed)
    return [sorted(rng.sample(range(1, n + 1), k)) for _ in range(draws)]


def chi_square(counts: Counter, n: int, total: int) -> float:
    """Chi-square statistic against a uniform distribution of numbers."""
    expected = total / n
    return sum((counts.get(i, 0) - expected) ** 2 / expected for i in range(1, n + 1))


if __name__ == "__main__":
    n, k = 49, 6
    h = history(n, k)
    c = Counter(x for d in h for x in d)
    print("hot :", c.most_common(5))
    print("cold:", sorted(c.items(), key=lambda t: t[1])[:5])
    print(f"chi-square: {chi_square(c, n, len(h) * k):.1f} (df={n-1}; ~{n-1} is typical)")
