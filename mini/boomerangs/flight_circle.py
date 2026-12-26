"""Estimate the radius of a boomerang's circular flight path."""
import math


def circle_radius(speed_ms: float, spin_rps: float, moment: float = 0.0012, mass: float = 0.1, lift_arm: float = 0.04) -> float:
    """Rough radius (m): gyroscopic precession turns the path; faster spin gives a tighter turn.

    Precession rate ~ (lift * arm) / (I * omega); radius = v / precession rate.
    """
    omega = 2 * math.pi * spin_rps
    lift = 0.5 * 1.225 * speed_ms ** 2 * 0.03 * 0.8  # area 0.03 m^2, CL 0.8
    precession = lift * lift_arm / (moment * omega)
    return speed_ms / precession


if __name__ == "__main__":
    for s in (15, 20, 25):
        print(f"speed {s} m/s, 10 rev/s -> radius {circle_radius(s, 10):.1f} m")
