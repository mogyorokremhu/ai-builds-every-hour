"""Gambler's ruin: exact win probability vs. simulation."""
import random


def exact_win(start: int, goal: int, p: float = 0.5) -> float:
    """Probability of reaching `goal` before 0 starting from `start`."""
    if p == 0.5:
        return start / goal
    q = 1 - p
    r = q / p
    return (1 - r**start) / (1 - r**goal)


def simulate(start: int, goal: int, p: float, trials: int, rng: random.Random) -> float:
    wins = 0
    for _ in range(trials):
        x = start
        while 0 < x < goal:
            x += 1 if rng.random() < p else -1
        wins += x == goal
    return wins / trials


if __name__ == "__main__":
    rng = random.Random(7)
    for p in (0.5, 0.48, 0.55):
        print(f"p={p}: exact {exact_win(10, 20, p):.4f}  sim {simulate(10, 20, p, 5000, rng):.4f}")
