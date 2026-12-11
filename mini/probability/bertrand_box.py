"""Bertrand's box: given a gold coin was drawn, P(other coin is gold) = 2/3."""
import random
from fractions import Fraction


def exact() -> Fraction:
    # boxes: GG, GS, SS; drawing a gold coin: GG gives 2 ways, GS gives 1
    return Fraction(2, 3)


def simulate(trials: int = 60000, seed: int = 3) -> float:
    rng = random.Random(seed)
    boxes = [("G", "G"), ("G", "S"), ("S", "S")]
    gold = both = 0
    for _ in range(trials):
        a, b = rng.choice(boxes)
        if rng.random() < 0.5:
            a, b = b, a
        if a == "G":
            gold += 1
            both += b == "G"
    return both / gold


if __name__ == "__main__":
    e, s = float(exact()), simulate()
    print(f"exact={e:.4f} simulated={s:.4f}")
    assert abs(e - s) < 0.01
    print("ok")
