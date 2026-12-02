"""Estimate pi by throwing random darts at a unit square. Usage: python monte_carlo_pi.py [samples] [seed]"""
import random
import sys


def estimate(samples: int, seed: int = 1) -> float:
    rng = random.Random(seed)
    inside = sum(1 for _ in range(samples) if rng.random() ** 2 + rng.random() ** 2 <= 1)
    return 4 * inside / samples


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 100000
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 1
    for k in (n // 100, n // 10, n):
        print(f"{k:>9} samples: pi ~ {estimate(k, seed):.5f}")
