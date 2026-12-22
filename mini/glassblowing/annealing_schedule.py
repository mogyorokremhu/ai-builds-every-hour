"""Annealing schedule estimator: slower for thicker glass so internal stress doesn't crack it."""
from __future__ import annotations

ANNEAL_C = 515   # soda-lime annealing point
STRAIN_C = 475


def cool_rate_c_per_hour(thickness_mm: float) -> float:
    """Allowed cooling rate through the anneal range; scales with 1/thickness^2."""
    return max(5.0, 600.0 / (thickness_mm**2))


def schedule(thickness_mm: float, soak_min: float = 30.0) -> list[tuple[str, float, float]]:
    """Return (stage, target_C, minutes) steps from anneal soak to room temperature (25 C)."""
    rate = cool_rate_c_per_hour(thickness_mm)
    t1 = (ANNEAL_C - STRAIN_C) / rate * 60
    fast = rate * 4
    t2 = (STRAIN_C - 25) / fast * 60
    return [("soak", ANNEAL_C, soak_min), ("slow cool to strain", STRAIN_C, round(t1)), ("free cool to room", 25, round(t2))]


if __name__ == "__main__":
    for mm in (2, 6, 15):
        print(f"{mm} mm:", [(s, c, m) for s, c, m in schedule(mm)])
