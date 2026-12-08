"""Escape velocity, orbital speed and surface gravity for a few bodies."""
import math

G = 6.674e-11
BODIES = {  # name: (mass kg, radius m)
    "Moon": (7.342e22, 1.7374e6),
    "Mars": (6.417e23, 3.3895e6),
    "Earth": (5.972e24, 6.371e6),
    "Jupiter": (1.898e27, 6.9911e7),
    "Sun": (1.989e30, 6.957e8),
}


def escape_velocity(mass: float, radius: float) -> float:
    return math.sqrt(2 * G * mass / radius)


def circular_orbit_speed(mass: float, radius: float) -> float:
    return math.sqrt(G * mass / radius)


def surface_gravity(mass: float, radius: float) -> float:
    return G * mass / radius ** 2


if __name__ == "__main__":
    print(f"{'body':8}{'g m/s2':>9}{'orbit km/s':>12}{'escape km/s':>13}")
    for n, (m, r) in BODIES.items():
        print(f"{n:8}{surface_gravity(m, r):9.2f}{circular_orbit_speed(m, r)/1e3:12.2f}{escape_velocity(m, r)/1e3:13.2f}")
