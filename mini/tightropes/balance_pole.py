"""Moment of inertia of a walker's balance pole and its roll-back time scale."""
import math


def pole_inertia(mass_kg: float, length_m: float) -> float:
    """Uniform rod about its centre: m*L^2/12."""
    return mass_kg * length_m ** 2 / 12


def fall_time_constant(height_m: float, g: float = 9.81) -> float:
    """Inverted-pendulum time constant sqrt(h/g): how fast a lean grows."""
    return math.sqrt(height_m / g)


if __name__ == "__main__":
    for m, l in ((5, 4), (8, 6), (14, 9)):
        print(f"pole {m:2d} kg x {l} m: I = {pole_inertia(m, l):5.1f} kg m^2")
    print(f"lean time constant (CoM 1.0 m): {fall_time_constant(1.0):.2f} s")
