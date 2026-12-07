"""Escape and circular-orbit velocities from mass and radius."""
from math import sqrt

G = 6.674e-11
BODIES = {"earth": (5.972e24, 6.371e6), "moon": (7.342e22, 1.737e6),
          "mars": (6.417e23, 3.39e6), "jupiter": (1.898e27, 6.9911e7),
          "sun": (1.989e30, 6.957e8)}


def escape(m: float, r: float) -> float:
    return sqrt(2 * G * m / r)


def orbital(m: float, r: float) -> float:
    return sqrt(G * m / r)


if __name__ == "__main__":
    for n, (m, r) in BODIES.items():
        print(f"{n:8s} escape {escape(m, r)/1000:7.2f} km/s  surface orbit {orbital(m, r)/1000:7.2f} km/s")
