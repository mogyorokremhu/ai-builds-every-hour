"""Surface area of a dome-shaped umbrella canopy and fabric needed."""
import math


def dome_area(radius: float, height: float) -> float:
    """Spherical-cap area for a canopy of base radius and rise height."""
    return math.pi * (radius ** 2 + height ** 2)


def fabric_needed(radius: float, height: float, waste: float = 0.15) -> float:
    return dome_area(radius, height) * (1 + waste)


if __name__ == "__main__":
    for r, h in [(0.5, 0.2), (0.6, 0.25), (0.75, 0.3)]:
        print(f"r={r} h={h}: canopy {dome_area(r, h):.3f} m2, fabric {fabric_needed(r, h):.3f} m2")
