"""Horizontal drift of a flake sinking through a slowly swirling globe.

Flake sinks at terminal velocity while the fluid rotates like a solid body; drift = omega * r * t."""
import math


def drift_arc(omega_rad_s: float, radius_m: float, fall_time_s: float) -> float:
    """Arc length (m) travelled sideways by a flake carried at radius r."""
    return omega_rad_s * radius_m * fall_time_s


def revolutions(omega_rad_s: float, fall_time_s: float) -> float:
    return omega_rad_s * fall_time_s / (2 * math.pi)


if __name__ == "__main__":
    for w in (0.1, 0.5, 1.0):
        print(f"omega={w}: arc={drift_arc(w, 0.03, 20):.2f} m, revs={revolutions(w, 20):.2f}")
    assert abs(revolutions(2 * math.pi, 1) - 1) < 1e-9
    assert drift_arc(0, 0.03, 20) == 0
    print("ok")
