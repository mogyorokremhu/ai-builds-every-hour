"""Fluid volume of a spherical snow globe with a base figure: how much liquid to fill it.

Sphere volume minus the submerged figure; reports the ml needed and a fill percentage."""
import math


def sphere_ml(diameter_cm: float) -> float:
    return 4 / 3 * math.pi * (diameter_cm / 2) ** 3


def fill_ml(diameter_cm: float, figure_ml: float, air_bubble_pct: float = 2.0) -> float:
    return (sphere_ml(diameter_cm) - figure_ml) * (1 - air_bubble_pct / 100)


if __name__ == "__main__":
    for d in (6, 8, 10, 12):
        print(f"{d:2d} cm globe: {sphere_ml(d):6.0f} ml total, fill {fill_ml(d, d ** 3 * 0.05):6.0f} ml")
    assert abs(sphere_ml(10) - 523.6) < 0.1
    assert fill_ml(10, 0, 0) == sphere_ml(10)
    print("ok")
