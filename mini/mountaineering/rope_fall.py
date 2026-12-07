"""Climbing fall factor and peak impact force on the top piece of protection.

fall factor f = fall height / rope length paid out.
Peak force on the climber: F = m g + sqrt((m g)^2 + 2 m g EA f)
where EA is the rope's elastic modulus in newtons (about 20 kN for dynamic ropes).
"""
from __future__ import annotations

import math

G = 9.81


def fall_factor(fall_height_m: float, rope_out_m: float) -> float:
    """Fall factor; 2.0 is the theoretical maximum on a single rope."""
    if rope_out_m <= 0:
        raise ValueError("rope_out_m must be positive")
    return fall_height_m / rope_out_m


def impact_force_n(mass_kg: float, factor: float, modulus_n: float = 20000.0) -> float:
    """Peak force in newtons on the falling climber."""
    weight = mass_kg * G
    return weight + math.sqrt(weight * weight + 2.0 * weight * modulus_n * factor)


def main() -> None:
    mass = 80.0
    scenarios = [
        ("Sport fall, 5 m of rope, 2 m fall", 2.0, 5.0),
        ("Long pitch, 30 m rope, 6 m fall", 6.0, 30.0),
        ("Fall onto belay (factor 2)", 10.0, 5.0),
    ]
    for label, height, rope in scenarios:
        f = fall_factor(height, rope)
        force = impact_force_n(mass, f) / 1000.0
        print(f"{label:<36} f={f:.2f}  peak {force:.1f} kN")


if __name__ == "__main__":
    main()
