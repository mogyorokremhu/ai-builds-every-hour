"""Tidal acceleration differences across Earth from the Moon and the Sun."""

G = 6.674e-11
EARTH_RADIUS = 6.371e6
BODIES = {"Moon": (7.342e22, 3.844e8), "Sun": (1.989e30, 1.496e11)}


def tidal_acceleration(mass: float, distance: float, radius: float = EARTH_RADIUS) -> float:
    """Differential (stretching) acceleration 2GMr/d^3 in m/s^2."""
    return 2 * G * mass * radius / distance**3


def main() -> None:
    moon = tidal_acceleration(*BODIES["Moon"])
    for name, (mass, dist) in BODIES.items():
        a = tidal_acceleration(mass, dist)
        print(f"{name:5s} tidal acceleration {a:.3e} m/s^2  ({a / moon:.2f} x Moon)")


if __name__ == "__main__":
    main()
