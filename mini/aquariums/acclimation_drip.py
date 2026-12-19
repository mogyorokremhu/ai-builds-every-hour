"""Drip acclimation planner: how long to drip so bag water converges on tank water."""

import math


def drips_needed(bag_value: float, tank_value: float, step_fraction: float = 0.5, tol: float = 0.05) -> int:
    """Number of bag-volume doublings until the difference falls under tol of the start gap."""
    if bag_value == tank_value:
        return 0
    return math.ceil(math.log(tol) / math.log(1 - step_fraction))


def schedule(bag_ml: float, ml_per_min: float, doublings: int) -> list[tuple[int, float, float]]:
    """Return (step, minutes_so_far, bag_volume_ml) with the bag doubling each step."""
    out, vol, t = [], bag_ml, 0.0
    for i in range(1, doublings + 1):
        added = vol  # adding vol again doubles the volume
        t += added / ml_per_min
        vol += added
        out.append((i, t, vol))
    return out


def mix_fraction(doublings: int) -> float:
    """Fraction of the bag that is tank water after n doublings (bag water halves each time)."""
    return 1 - 0.5 ** doublings


if __name__ == "__main__":
    n = drips_needed(8.2, 7.4)
    print(f"{n} doublings for 95% convergence")
    for step, t, vol in schedule(250, 60, 4):
        print(f"step {step}: {t:5.1f} min, {vol:6.0f} ml, {mix_fraction(step):.0%} tank water")
