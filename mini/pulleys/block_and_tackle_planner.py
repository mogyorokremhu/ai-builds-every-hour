"""Pick the smallest block-and-tackle that lets one person lift a load."""
from __future__ import annotations

import math


def ropes_needed(load_kg: float, max_pull_kg: float, efficiency: float = 0.95) -> int:
    """Fewest supporting rope segments so the haul force stays under `max_pull_kg` (friction included)."""
    if load_kg <= 0 or max_pull_kg <= 0:
        raise ValueError("load and pull must be positive")
    n = 1
    while load_kg / (n * efficiency ** n) > max_pull_kg:
        n += 1
        if n > 40:
            raise ValueError("no practical tackle can do that")
    return n


def sheaves_for(ropes: int) -> tuple[int, int]:
    """(fixed, moving) sheave counts for a tackle with `ropes` segments at the load (haul from fixed block)."""
    moving = math.ceil(ropes / 2)
    fixed = ropes - moving + 1 if ropes % 2 == 0 else ropes - moving
    return max(fixed, 1), moving


def plan(load_kg: float, lift_m: float, max_pull_kg: float = 25.0) -> str:
    try:
        n = ropes_needed(load_kg, max_pull_kg)
    except ValueError:
        return f"{load_kg:g} kg: friction makes any tackle too heavy for a {max_pull_kg:g} kg pull; use a winch"
    fixed, moving = sheaves_for(n)
    return (f"{load_kg:g} kg / {lift_m:g} m: {n} rope segments, {fixed} fixed + {moving} moving sheaves, "
            f"haul {lift_m * n:g} m of rope")


if __name__ == "__main__":
    for load in (30, 120, 400, 900):
        print(plan(load, 3))
