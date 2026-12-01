"""Dice duels (higher roll wins, ties reroll) with an Elo rating update to rank dice."""
import random

DICE = {"d4": 4, "d6": 6, "d8": 8, "d12": 12, "d20": 20}


def duel(rng: random.Random, a: int, b: int) -> int:
    """Return 1 if A wins, 0 if B wins; ties reroll."""
    while True:
        x, y = rng.randint(1, a), rng.randint(1, b)
        if x != y:
            return int(x > y)


def expected(ra: float, rb: float) -> float:
    return 1 / (1 + 10 ** ((rb - ra) / 400))


def main() -> None:
    rng = random.Random(7)
    ratings = {k: 1000.0 for k in DICE}
    names = list(DICE)
    for _ in range(4000):
        a, b = rng.sample(names, 2)
        score = duel(rng, DICE[a], DICE[b])
        ea = expected(ratings[a], ratings[b])
        ratings[a] += 8 * (score - ea)
        ratings[b] -= 8 * (score - ea)
    ranked = sorted(ratings, key=ratings.get, reverse=True)
    for k in ranked:
        print(f"{k:4s} {ratings[k]:7.1f}")
    assert ranked == ["d20", "d12", "d8", "d6", "d4"]
    print("ok")


if __name__ == "__main__":
    main()
