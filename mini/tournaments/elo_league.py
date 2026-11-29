"""Elo rating simulation: hidden true skills, ratings converge over a season."""
import random


def expected(ra: float, rb: float) -> float:
    return 1 / (1 + 10 ** ((rb - ra) / 400))


def update(ra: float, rb: float, score_a: float, k: float = 24) -> tuple[float, float]:
    ea = expected(ra, rb)
    return ra + k * (score_a - ea), rb + k * ((1 - score_a) - (1 - ea))


def season(skills: list[float], games: int, seed: int = 0) -> list[float]:
    rng = random.Random(seed)
    ratings = [1500.0] * len(skills)
    for _ in range(games):
        a, b = rng.sample(range(len(skills)), 2)
        a_wins = rng.random() < expected(skills[a], skills[b])
        ratings[a], ratings[b] = update(ratings[a], ratings[b], 1.0 if a_wins else 0.0)
    return ratings


if __name__ == "__main__":
    skills = [1800, 1650, 1500, 1350, 1200]
    r = season(skills, 3000)
    mean = sum(r) / len(r)
    for s, x in zip(skills, r):
        print(f"true {s}  estimated {x - mean + 1500:7.1f}")
    assert r == sorted(r, reverse=True), "ranking should match true order"
    assert abs(expected(1500, 1500) - 0.5) < 1e-12
    print("ranking recovered")
