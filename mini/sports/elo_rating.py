"""Elo rating updates: simulate a small league and print the rating table."""
import random


def expected(ra: float, rb: float) -> float:
    """Expected score of A against B."""
    return 1 / (1 + 10 ** ((rb - ra) / 400))


def update(ra: float, rb: float, score_a: float, k: float = 32) -> tuple[float, float]:
    ea = expected(ra, rb)
    return ra + k * (score_a - ea), rb + k * ((1 - score_a) - (1 - ea))


def main() -> None:
    rng = random.Random(1)
    strength = {"Ash": 1700, "Birch": 1550, "Cedar": 1500, "Dogwood": 1350}
    rating = {n: 1500.0 for n in strength}
    names = list(strength)
    for _ in range(400):
        a, b = rng.sample(names, 2)
        win = rng.random() < expected(strength[a], strength[b])
        rating[a], rating[b] = update(rating[a], rating[b], 1.0 if win else 0.0)
    for n, r in sorted(rating.items(), key=lambda kv: -kv[1]):
        print(f"{n:<8} {r:7.1f}  (true {strength[n]})")


if __name__ == "__main__":
    main()
