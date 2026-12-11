"""Dining philosophers: naive left-then-right deadlocks, resource ordering does not.
Usage: python dining_philosophers.py"""
from __future__ import annotations


def run(n: int, ordered: bool, rounds: int = 50) -> str:
    """Lock-step simulation: each round every idle philosopher grabs forks one at a time."""
    held: dict[int, list[int]] = {i: [] for i in range(n)}
    owner: dict[int, int] = {}
    meals = 0
    for _ in range(rounds):
        progressed = False
        for p in range(n):
            forks = sorted((p, (p + 1) % n)) if ordered else [p, (p + 1) % n]
            if len(held[p]) == 2:  # finished eating: release
                for f in held[p]:
                    del owner[f]
                held[p] = []
                meals += 1
                progressed = True
            elif forks[len(held[p])] not in owner:
                f = forks[len(held[p])]
                owner[f] = p
                held[p].append(f)
                progressed = True
        if not progressed:
            return f"DEADLOCK after {meals} meals"
    return f"ok, {meals} meals"


if __name__ == "__main__":
    for ordered in (False, True):
        print(f"{'ordered' if ordered else 'naive':8s}: {run(5, ordered)}")
