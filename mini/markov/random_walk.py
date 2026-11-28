"""Gambler's ruin: simulate and compare with the exact win probability."""
import random


def exact(start: int, goal: int, p: float) -> float:
    if p == 0.5:
        return start / goal
    r = (1 - p) / p
    return (1 - r ** start) / (1 - r ** goal)


def simulate(start: int, goal: int, p: float, trials: int, seed: int = 42) -> float:
    rng = random.Random(seed)
    wins = 0
    for _ in range(trials):
        x = start
        while 0 < x < goal:
            x += 1 if rng.random() < p else -1
        wins += x == goal
    return wins / trials


if __name__ == "__main__":
    for p in (0.5, 0.45):
        e, s = exact(10, 20, p), simulate(10, 20, p, 5000)
        print(f"p={p}: exact={e:.3f} simulated={s:.3f}")
        assert abs(e - s) < 0.04
    print("ok")
