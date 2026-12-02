"""Simulate the birthday paradox and compare with the exact probability. Usage: python birthday_paradox.py [trials] [seed]"""
import random
import sys


def exact(n: int) -> float:
    p = 1.0
    for i in range(n):
        p *= (365 - i) / 365
    return 1 - p


def simulate(n: int, trials: int, rng: random.Random) -> float:
    hits = 0
    for _ in range(trials):
        days = [rng.randrange(365) for _ in range(n)]
        hits += len(set(days)) < n
    return hits / trials


if __name__ == "__main__":
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    print("people  simulated  exact")
    for n in (10, 20, 23, 30, 40, 50):
        print(f"{n:>6}  {simulate(n, trials, rng):9.3f}  {exact(n):.3f}")
