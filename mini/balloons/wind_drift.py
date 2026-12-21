"""Where does a balloon land? Stack wind layers by altitude and integrate the drift."""
import math

# (floor altitude m, speed m/s, direction the wind blows TOWARD, degrees clockwise from north)
LAYERS = [(0, 2.0, 90), (300, 4.0, 120), (800, 7.0, 180)]


def wind_at(altitude: float) -> tuple[float, float]:
    """Return (speed, bearing) of the highest layer at or below `altitude`."""
    chosen = LAYERS[0]
    for layer in LAYERS:
        if altitude >= layer[0]:
            chosen = layer
    return chosen[1], chosen[2]


def drift(profile: list[tuple[float, float]]) -> tuple[float, float]:
    """profile: [(altitude_m, minutes)]. Returns (east_m, north_m) displacement."""
    east = north = 0.0
    for alt, minutes in profile:
        speed, bearing = wind_at(alt)
        d = speed * minutes * 60
        east += d * math.sin(math.radians(bearing))
        north += d * math.cos(math.radians(bearing))
    return east, north


if __name__ == "__main__":
    e, n = drift([(100, 10), (500, 20), (900, 15), (200, 10)])
    print(f"landing {e:.0f} m east, {n:.0f} m north ({math.hypot(e, n) / 1000:.1f} km from launch)")
