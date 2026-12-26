"""Coupon collector: draws needed to see all n kinds vs theory n*H(n). Usage: python coupon_collector.py [trials] [seed]"""
import random
import sys


def draws_needed(n: int, rng: random.Random) -> int:
    seen, draws = set(), 0
    while len(seen) < n:
        seen.add(rng.randrange(n))
        draws += 1
    return draws


def theory(n: int) -> float:
    return n * sum(1 / k for k in range(1, n + 1))


if __name__ == "__main__":
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    print("kinds  simulated  theory")
    for n in (5, 10, 25, 50, 100):
        avg = sum(draws_needed(n, rng) for _ in range(trials)) / trials
        print(f"{n:>5}  {avg:9.1f}  {theory(n):6.1f}")
