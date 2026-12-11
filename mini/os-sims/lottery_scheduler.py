"""Lottery scheduling: CPU share is proportional to ticket count. Usage: python lottery_scheduler.py"""
from __future__ import annotations

import random


def simulate(tickets: dict[str, int], quanta: int, seed: int = 1) -> dict[str, int]:
    """Run `quanta` lotteries; return quanta won per process."""
    rng = random.Random(seed)
    names = list(tickets)
    total = sum(tickets.values())
    wins = dict.fromkeys(names, 0)
    for _ in range(quanta):
        pick = rng.randrange(total)
        for n in names:
            if pick < tickets[n]:
                wins[n] += 1
                break
            pick -= tickets[n]
    return wins


if __name__ == "__main__":
    t = {"A": 100, "B": 50, "C": 10}
    wins = simulate(t, 10000)
    for n, w in wins.items():
        print(f"{n}: tickets={t[n]:3d} expected={t[n] / sum(t.values()):6.1%} actual={w / 10000:6.1%}")
