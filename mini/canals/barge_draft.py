"""Barge draft and payload: how deep a loaded barge sits and how much cargo a canal depth allows."""
from __future__ import annotations

WATER_DENSITY = 1000.0  # kg/m3


def draft(mass: float, length: float, beam: float, block: float = 0.85) -> float:
    """Draft in metres of a box-ish hull with block coefficient `block`."""
    return mass / (WATER_DENSITY * length * beam * block)


def max_payload(length: float, beam: float, empty_mass: float, water_depth: float,
                clearance: float = 0.3, block: float = 0.85) -> float:
    """Cargo (kg) that keeps `clearance` metres of water under the keel."""
    max_draft = water_depth - clearance
    return max(0.0, max_draft * WATER_DENSITY * length * beam * block - empty_mass)


def main() -> None:
    for load in (0, 50_000, 100_000, 150_000):
        print(f"{load:>7} kg cargo -> draft {draft(30_000 + load, 38, 5.0):.2f} m")
    print(f"Max payload in 1.8 m of water: {max_payload(38, 5.0, 30_000, 1.8):.0f} kg")


if __name__ == "__main__":
    main()
