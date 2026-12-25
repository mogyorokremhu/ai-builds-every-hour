"""Mechanical advantage of rope-and-pulley systems (ideal and with friction)."""
from __future__ import annotations


def ideal_advantage(supporting_ropes: int) -> int:
    """An ideal pulley system's advantage equals the number of rope segments holding the load."""
    if supporting_ropes < 1:
        raise ValueError("need at least one supporting rope segment")
    return supporting_ropes


def real_advantage(supporting_ropes: int, sheave_efficiency: float = 0.95) -> float:
    """Load force divided by haul force when every rope segment loses a little to friction."""
    if not 0 < sheave_efficiency <= 1:
        raise ValueError("efficiency must be in (0, 1]")
    n = ideal_advantage(supporting_ropes)
    return n * sheave_efficiency ** n


def haul_force(load_newtons: float, supporting_ropes: int, sheave_efficiency: float = 1.0) -> float:
    """Pull needed on the free end to hold a load steady."""
    return load_newtons / (supporting_ropes * (sheave_efficiency ** supporting_ropes))


def rope_to_pull(height: float, supporting_ropes: int) -> float:
    """Rope you must haul to lift the load `height` (distance trade-off)."""
    return height * ideal_advantage(supporting_ropes)


if __name__ == "__main__":
    for n in (1, 2, 3, 4, 6):
        print(f"{n} ropes: ideal {ideal_advantage(n)}x, pull {haul_force(500, n, 0.95):6.1f} N for 500 N, "
              f"{rope_to_pull(2, n):.0f} m of rope for 2 m lift")
