"""Kepler's third law: orbital period and speed for circular orbits."""
import math

G = 6.674e-11
M_SUN = 1.989e30
AU = 1.496e11


def period_years(a_au: float) -> float:
    """Period in years for a semi-major axis in AU (solar mass)."""
    return a_au ** 1.5


def circular_speed(a_au: float, mass: float = M_SUN) -> float:
    """Circular orbital speed in m/s."""
    return math.sqrt(G * mass / (a_au * AU))


if __name__ == "__main__":
    for name, a in (("Mercury", 0.387), ("Earth", 1.0), ("Mars", 1.524), ("Jupiter", 5.203)):
        print(f"{name:8} T={period_years(a):7.2f} y  v={circular_speed(a) / 1000:6.2f} km/s")
