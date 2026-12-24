"""How far wind carries sparks and how big a fire-free buffer should be."""
from __future__ import annotations


def spark_range_m(wind_kmh: float, flame_height_m: float) -> float:
    """Rough distance in metres that embers can travel downwind."""
    return flame_height_m * (2.0 + 0.9 * wind_kmh)


def buffer_m(wind_kmh: float, flame_height_m: float = 0.8) -> float:
    """Recommended cleared buffer downwind (spark range plus a 50% margin)."""
    return round(spark_range_m(wind_kmh, flame_height_m) * 1.5, 1)


def too_windy(wind_kmh: float) -> bool:
    """Above ~30 km/h most guides say do not light a fire."""
    return wind_kmh > 30


if __name__ == "__main__":
    for w in (0, 10, 20, 35):
        print(f"{w:2} km/h: buffer {buffer_m(w)} m{'  (do not light!)' if too_windy(w) else ''}")
