"""Rotational inertia of a plank with point-mass riders.

Usage: python moment_of_inertia.py [mass:position ...]   (kg, metres from pivot)
"""
import sys


def inertia(riders: list[tuple[float, float]], plank_mass: float = 20.0, length: float = 4.0) -> float:
    """I = plank (about its centre, pivot at centre) + sum m r^2."""
    return plank_mass * length**2 / 12 + sum(m * r * r for m, r in riders)


def main() -> None:
    args = sys.argv[1:] or ["30:1.5", "40:-1.5"]
    riders = [(float(a.split(":")[0]), float(a.split(":")[1])) for a in args]
    print(f"I = {inertia(riders):.2f} kg m^2")


if __name__ == "__main__":
    main()
