"""Pendulum clock length for a given beat period (small-angle approximation)."""
import math

G = 9.80665


def length_for_period(period_s: float) -> float:
    """Full swing period T = 2*pi*sqrt(L/g) -> L in metres."""
    return G * (period_s / (2 * math.pi)) ** 2


if __name__ == "__main__":
    # A seconds pendulum beats once per second: full period 2 s.
    print(f"seconds pendulum: {length_for_period(2.0):.4f} m")
    print(f"grandfather 1.5 s: {length_for_period(1.5):.4f} m")
    print(f"mantel 0.5 s: {length_for_period(0.5) * 100:.2f} cm")
