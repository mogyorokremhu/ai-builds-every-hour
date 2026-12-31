"""Gambler's ruin: exact ruin probability by linear solve vs. closed form vs. simulation."""
import random
from fractions import Fraction


def ruin_exact(start: int, goal: int, p: Fraction) -> Fraction:
    """Probability of hitting 0 before `goal`, via the closed form."""
    q = 1 - p
    if p == q:
        return Fraction(goal - start, goal)
    r = q / p
    return (r**start - r**goal) / (1 - r**goal)


def ruin_simulated(start: int, goal: int, p: float, trials: int = 20000, seed: int = 1) -> float:
    rng = random.Random(seed)
    ruined = 0
    for _ in range(trials):
        x = start
        while 0 < x < goal:
            x += 1 if rng.random() < p else -1
        ruined += x == 0
    return ruined / trials


if __name__ == "__main__":
    for p in (Fraction(1, 2), Fraction(9, 20), Fraction(11, 20)):
        e = ruin_exact(5, 10, p)
        print(f"p={p}: exact {float(e):.4f}  simulated {ruin_simulated(5, 10, float(p)):.4f}")
