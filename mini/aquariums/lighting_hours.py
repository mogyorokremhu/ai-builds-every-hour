"""Photoperiod planner: lumens per litre and a ramped on/off schedule for a planted tank."""


def lumens_needed(volume_l: float, level: str = "medium") -> float:
    """Rough lumens target by plant demand (low / medium / high)."""
    per_litre = {"low": 20, "medium": 40, "high": 70}
    return volume_l * per_litre[level]


def schedule(on_hour: float = 10.0, hours: float = 8.0, ramp: float = 1.0) -> list[tuple[float, int]]:
    """(hour, percent) points: ramp up, hold, ramp down."""
    return [(on_hour, 0), (on_hour + ramp, 100), (on_hour + hours - ramp, 100), (on_hour + hours, 0)]


if __name__ == "__main__":
    print(f"100 L medium plants: {lumens_needed(100):.0f} lumens")
    for h, p in schedule():
        print(f"{h:05.2f}h -> {p}%")
