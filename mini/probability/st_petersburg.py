"""St. Petersburg game: average payout grows ~ log2(games) while the true mean is infinite."""
import math
import random


def play(rng: random.Random) -> int:
    pay = 2
    while rng.random() < 0.5:
        pay *= 2
    return pay


def average(games: int, seed: int = 3) -> float:
    rng = random.Random(seed)
    return sum(play(rng) for _ in range(games)) / games


if __name__ == "__main__":
    for g in (100, 10000, 1000000):
        print(f"{g:>8} games: avg payout {average(g):8.2f}  (log2 = {math.log2(g):.1f})")
    assert average(1000000) > average(100) * 0.5
    print("ok")
