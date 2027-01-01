"""Path of a tornado: distance, heading and arrival time at a town."""
import math


def arrival(start: tuple[float, float], speed_kmh: float, heading_deg: float, town: tuple[float, float]):
    """Return (miss_distance_km, minutes_to_closest_approach); heading is compass degrees, x=east, y=north."""
    hx, hy = math.sin(math.radians(heading_deg)), math.cos(math.radians(heading_deg))
    dx, dy = town[0] - start[0], town[1] - start[1]
    along = dx * hx + dy * hy
    miss = abs(dx * hy - dy * hx)
    return miss, max(0.0, along) / speed_kmh * 60


if __name__ == "__main__":
    miss, mins = arrival((0, 0), 60, 90, (30, 2))
    assert abs(miss - 2) < 1e-9 and abs(mins - 30) < 1e-9
    assert arrival((0, 0), 60, 0, (0, -10))[1] == 0
    print(f"miss {miss:.1f} km in {mins:.0f} min")
