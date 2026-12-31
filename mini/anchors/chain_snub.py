"""Snubber length needed to keep a chain rode from snatching: energy absorbed by stretch."""
import math


def snubber_stretch(boat_kg: float, speed_ms: float, stiffness_n_per_m: float) -> float:
    """Stretch (m) at which spring energy 0.5*k*x^2 equals boat kinetic energy 0.5*m*v^2."""
    return speed_ms * math.sqrt(boat_kg / stiffness_n_per_m)


def peak_force(boat_kg: float, speed_ms: float, stiffness_n_per_m: float) -> float:
    return stiffness_n_per_m * snubber_stretch(boat_kg, speed_ms, stiffness_n_per_m)


def main() -> None:
    for k in (2000, 5000, 20000):
        print(f"k={k:6d} N/m: stretch {snubber_stretch(8000, 1.0, k):.2f} m, peak {peak_force(8000, 1.0, k) / 1000:.1f} kN")


if __name__ == "__main__":
    main()
