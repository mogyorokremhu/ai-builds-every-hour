"""Small-angle oscillation period of a seesaw whose pivot sits below its centre of mass... inverted:
a plank with centre of mass a distance d BELOW the pivot rocks like a physical pendulum.

Usage: python swing_period.py [mass] [d] [inertia]
"""
import math
import sys


def period(mass: float, d: float, inertia: float, g: float = 9.81) -> float:
    """T = 2 pi sqrt(I / (m g d))."""
    return 2 * math.pi * math.sqrt(inertia / (mass * g * d))


def main() -> None:
    m, d, i = (float(a) for a in (sys.argv[1:] + ["90", "0.1", "60"][len(sys.argv) - 1:])[:3])
    print(f"T = {period(m, d, i):.2f} s")


if __name__ == "__main__":
    main()
