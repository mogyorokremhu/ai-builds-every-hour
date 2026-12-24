"""Dog sled team: pulling power, pace and rest needs for a given load."""


def team_pull(dogs: int, pull_per_dog: float = 90.0) -> float:
    """Total sustained pull in newtons (small teams are slightly more efficient)."""
    eff = 1.0 - 0.01 * max(0, dogs - 4)
    return dogs * pull_per_dog * eff


def pace(dogs: int, load_kg: float, mu: float = 0.06) -> float:
    """Pace in km/h, from pull surplus over snow friction."""
    surplus = team_pull(dogs) - load_kg * 9.81 * mu
    return max(0.0, min(20.0, 6.0 + surplus / 25.0))


def rest_hours(distance_km: float, speed_kmh: float) -> float:
    """Rest after running: roughly one hour per 4 hours of travel."""
    return (distance_km / speed_kmh) / 4 if speed_kmh else 0.0


if __name__ == "__main__":
    for n in (4, 6, 8, 12):
        s = pace(n, 250)
        print(f"{n:2d} dogs: pull {team_pull(n):6.0f} N, {s:4.1f} km/h, rest {rest_hours(60, s):.1f} h per 60 km")
