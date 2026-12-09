"""Factored load combinations for bridge design (simplified LRFD style)."""
from __future__ import annotations

FACTORS = {
    "Strength I": {"dead": 1.25, "live": 1.75, "wind": 0.0},
    "Strength III": {"dead": 1.25, "live": 0.0, "wind": 1.4},
    "Service I": {"dead": 1.0, "live": 1.0, "wind": 0.3},
}


def combine(dead: float, live: float, wind: float) -> dict[str, float]:
    """Return each combination's factored load (kN/m)."""
    return {name: f["dead"] * dead + f["live"] * live + f["wind"] * wind for name, f in FACTORS.items()}


if __name__ == "__main__":
    res = combine(dead=30.0, live=18.0, wind=6.0)
    for name, v in res.items():
        print(f"{name:13s} {v:7.1f} kN/m")
    print("governing:", max(res, key=res.get))
