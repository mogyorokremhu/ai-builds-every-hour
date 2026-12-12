"""Metropolis-Hastings: sample a discrete target distribution with a random-walk chain."""
import random
from collections import Counter

TARGET = [1, 2, 4, 8, 4, 2, 1]  # unnormalised weights over states 0..6


def run(steps=200_000, seed=3):
    rng = random.Random(seed)
    x, counts = 3, Counter()
    for _ in range(steps):
        y = x + rng.choice((-1, 1))
        if 0 <= y < len(TARGET) and rng.random() < TARGET[y] / TARGET[x]:
            x = y
        counts[x] += 1
    return counts


if __name__ == "__main__":
    counts, total, z = run(), 200_000, sum(TARGET)
    print("state  sampled  exact")
    for i, w in enumerate(TARGET):
        print(f"{i:>5}  {counts[i] / total:7.4f}  {w / z:6.4f}")
