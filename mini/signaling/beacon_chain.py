"""Beacon chain: how many hilltop fires relay a warning along a route, and how fast."""
import math


def horizon_km(height_m: float) -> float:
    """Distance to the horizon from a height (3.57 * sqrt(h) km, standard refraction)."""
    return 3.57 * math.sqrt(height_m)


def visible_km(h1: float, h2: float) -> float:
    """Max line-of-sight distance between two hilltops of given heights."""
    return horizon_km(h1) + horizon_km(h2)


def beacons_needed(route_km: float, hill_m: float) -> int:
    """Beacons on equal hills so each sees the next, including both ends."""
    hop = visible_km(hill_m, hill_m)
    return math.ceil(route_km / hop) + 1


def relay_minutes(beacons: int, delay_min: float = 2.0) -> float:
    """Time for the warning to travel: each station needs delay_min to spot and light."""
    return (beacons - 1) * delay_min


if __name__ == "__main__":
    for hill in (100, 300, 600):
        n = beacons_needed(500, hill)
        print(f"{hill:4d} m hills: hop {visible_km(hill, hill):5.1f} km, "
              f"{n:3d} beacons, 500 km in {relay_minutes(n):5.1f} min")
