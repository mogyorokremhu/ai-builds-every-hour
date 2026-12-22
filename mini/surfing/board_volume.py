"""Suggest a surfboard volume (litres) from rider weight and skill."""
from __future__ import annotations

FACTORS = {"beginner": 0.75, "intermediate": 0.5, "advanced": 0.38, "expert": 0.32}


def board_litres(weight_kg: float, skill: str) -> float:
    """Volume = weight * factor; raises KeyError for an unknown skill."""
    return round(weight_kg * FACTORS[skill], 1)


if __name__ == "__main__":
    for skill in FACTORS:
        print(f"{skill:<13} 75 kg -> {board_litres(75, skill)} L")
