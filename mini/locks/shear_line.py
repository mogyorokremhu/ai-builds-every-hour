"""Shear line model: which pin stacks bind first and how a tension wrench sets the picking order.

Run: python shear_line.py
"""
import random


def binding_order(tolerances: list[float], seed: int = 1) -> list[int]:
    """Pins bind in order of increasing 'slack' (tightest tolerance first); ties broken by seed."""
    rng = random.Random(seed)
    return sorted(range(len(tolerances)), key=lambda i: (tolerances[i], rng.random()))


def pick_steps(tolerances: list[float], false_set_chance: float = 0.15, seed: int = 1) -> int:
    """Count manipulations to set all pins; each false set costs one extra step."""
    rng = random.Random(seed)
    steps = 0
    for _ in binding_order(tolerances, seed):
        steps += 1
        while rng.random() < false_set_chance:
            steps += 1
    return steps


if __name__ == "__main__":
    tol = [0.04, 0.02, 0.05, 0.03, 0.06]
    print("binding order (pin index):", binding_order(tol))
    print("expected steps over 1000 locks:",
          sum(pick_steps(tol, seed=s) for s in range(1000)) / 1000)
