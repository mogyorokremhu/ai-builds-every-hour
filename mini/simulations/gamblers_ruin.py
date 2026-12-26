"""Gambler's ruin: chance of reaching a goal before going broke. Usage: python gamblers_ruin.py [trials] [seed]"""
import random
import sys


def play(start: int, goal: int, p: float, rng: random.Random) -> bool:
    money = start
    while 0 < money < goal:
        money += 1 if rng.random() < p else -1
    return money == goal


def exact(start: int, goal: int, p: float) -> float:
    if abs(p - 0.5) < 1e-12:
        return start / goal
    r = (1 - p) / p
    return (1 - r**start) / (1 - r**goal)


if __name__ == "__main__":
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    print("start goal    p  simulated  exact")
    for start, goal, p in ((5, 10, 0.5), (10, 20, 0.5), (10, 20, 0.48), (10, 20, 0.52), (20, 100, 0.49)):
        wins = sum(play(start, goal, p, rng) for _ in range(trials)) / trials
        print(f"{start:>5} {goal:>4} {p:.2f}  {wins:9.3f}  {exact(start, goal, p):.3f}")
