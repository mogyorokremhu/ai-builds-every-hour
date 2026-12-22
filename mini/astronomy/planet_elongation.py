"""Elongation of an inner/outer planet from circular orbits (heliocentric longitudes).

Run: python planet_elongation.py
"""
import math

AU = {"mercury": 0.387, "venus": 0.723, "mars": 1.524, "jupiter": 5.203, "saturn": 9.537}


def elongation(planet: str, planet_lon_deg: float, earth_lon_deg: float) -> float:
    """Sun-Earth-planet angle in degrees (0..180) for circular coplanar orbits."""
    r = AU[planet]
    a, b = math.radians(planet_lon_deg), math.radians(earth_lon_deg)
    px, py = r * math.cos(a) - math.cos(b), r * math.sin(a) - math.sin(b)  # Earth -> planet
    sx, sy = -math.cos(b), -math.sin(b)                                    # Earth -> Sun
    dot = px * sx + py * sy
    return math.degrees(math.acos(dot / (math.hypot(px, py) * math.hypot(sx, sy))))


def max_elongation(planet: str) -> float:
    """Greatest elongation of an inner planet: asin(a)."""
    a = AU[planet]
    if a >= 1:
        raise ValueError("only inner planets have a maximum elongation")
    return math.degrees(math.asin(a))


if __name__ == "__main__":
    for p in ("mercury", "venus"):
        print(f"{p}: max elongation {max_elongation(p):.1f} deg")
    for lon in (0, 30, 60, 90, 180):
        print(f"Mars at {lon:3d} deg, Earth at 0: elongation {elongation('mars', lon, 0):6.1f}")
