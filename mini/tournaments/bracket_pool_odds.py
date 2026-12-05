"""Estimate each seed's title odds in a seeded single-elimination bracket with Monte Carlo."""
import random


def title_odds(skill: list[float], trials: int = 5000, seed: int = 0) -> list[float]:
    rng = random.Random(seed)
    n = len(skill)
    assert n & (n - 1) == 0, "power of two required"
    wins = [0] * n
    for _ in range(trials):
        alive = list(range(n))
        while len(alive) > 1:
            nxt = []
            for i in range(0, len(alive), 2):
                a, b = alive[i], alive[i + 1]
                nxt.append(a if rng.random() < skill[a] / (skill[a] + skill[b]) else b)
            alive = nxt
        wins[alive[0]] += 1
    return [w / trials for w in wins]


if __name__ == "__main__":
    skill = [8, 7, 6, 5, 4, 3, 2, 1]
    odds = title_odds(skill)
    assert abs(sum(odds) - 1) < 1e-9
    assert odds[0] > odds[-1]
    for i, o in enumerate(odds):
        print(f"seed {i + 1}: {o:.1%}")
