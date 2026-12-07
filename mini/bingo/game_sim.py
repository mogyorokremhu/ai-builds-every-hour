"""Simulate bingo games: how many calls until the first card wins?"""
import random
import statistics

from card import make_card
from checker import winning_lines


def play(rng: random.Random, players: int) -> int:
    cards = [make_card(rng) for _ in range(players)]
    balls = list(range(1, 76))
    rng.shuffle(balls)
    called: set[int] = set()
    for n, b in enumerate(balls, 1):
        called.add(b)
        if any(winning_lines(c, called) for c in cards):
            return n
    return 75


if __name__ == "__main__":
    rng = random.Random(1)
    for p in (1, 10, 50):
        runs = [play(rng, p) for _ in range(200)]
        print(f"{p:>3} players: mean {statistics.mean(runs):.1f} calls, min {min(runs)}, max {max(runs)}")
    assert statistics.mean([play(rng, 50) for _ in range(50)]) < statistics.mean([play(rng, 1) for _ in range(50)])
    print("ok")
