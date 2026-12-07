"""Naismith's rule (with Langmuir's descent correction) for hill-walking times.

Naismith: 5 km/h on the flat plus 1 minute per 10 m of ascent.
Langmuir: subtract 10 min per 300 m of gentle descent (5-12 degrees) and
add 10 min per 300 m of steep descent (over 12 degrees).
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Leg:
    """One section of a route."""
    name: str
    distance_km: float
    ascent_m: float = 0.0
    gentle_descent_m: float = 0.0
    steep_descent_m: float = 0.0


def leg_minutes(leg: Leg) -> float:
    """Walking time for one leg in minutes (never below the flat-walking time minus nothing negative)."""
    minutes = leg.distance_km / 5.0 * 60.0
    minutes += leg.ascent_m / 10.0
    minutes -= leg.gentle_descent_m / 300.0 * 10.0
    minutes += leg.steep_descent_m / 300.0 * 10.0
    return max(minutes, 0.0)


def fmt(minutes: float) -> str:
    """Format minutes as H:MM."""
    total = int(round(minutes))
    return f"{total // 60}:{total % 60:02d}"


def plan(legs: list[Leg], rest_per_hour: float = 5.0) -> tuple[float, float]:
    """Return (moving minutes, total minutes including rests)."""
    moving = sum(leg_minutes(leg) for leg in legs)
    return moving, moving + moving / 60.0 * rest_per_hour


def main() -> None:
    legs = [
        Leg("Hut to saddle", 4.0, ascent_m=600),
        Leg("Saddle to summit", 2.0, ascent_m=400),
        Leg("Summit to scree", 1.5, steep_descent_m=450),
        Leg("Scree to hut", 3.5, gentle_descent_m=550),
    ]
    for leg in legs:
        print(f"{leg.name:<18} {leg.distance_km:>4.1f} km  {fmt(leg_minutes(leg))}")
    moving, total = plan(legs)
    print(f"moving time {fmt(moving)}, with rests {fmt(total)}")


if __name__ == "__main__":
    main()
