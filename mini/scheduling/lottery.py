"""Lottery scheduling: each process holds tickets; a seeded draw picks who runs each quantum.

Run: python lottery.py
"""
import random


def simulate(tickets: dict[str, int], quanta: int, seed: int = 1) -> dict[str, int]:
    """Return how many quanta each process won."""
    rng = random.Random(seed)
    names = list(tickets)
    wins = {n: 0 for n in names}
    total = sum(tickets.values())
    for _ in range(quanta):
        pick = rng.randrange(total)
        for n in names:
            if pick < tickets[n]:
                wins[n] += 1
                break
            pick -= tickets[n]
    return wins


if __name__ == "__main__":
    t = {"A": 60, "B": 30, "C": 10}
    w = simulate(t, 10000)
    for n, c in w.items():
        print(f"{n}: {t[n]} tickets -> {c / 100:.1f}% of CPU")
    assert abs(w["A"] / 10000 - 0.6) < 0.03 and abs(w["C"] / 10000 - 0.1) < 0.03
    print("ok")
