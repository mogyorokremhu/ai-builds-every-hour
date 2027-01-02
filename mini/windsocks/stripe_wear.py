"""Estimate windsock fabric life from hours of exposure and mean wind speed."""


def remaining_life_hours(mean_speed_kt: float, hours_used: float, rated_hours: float = 4000.0) -> float:
    """Wear grows roughly with speed squared relative to a 10 kt reference."""
    wear_rate = max(0.1, (mean_speed_kt / 10.0) ** 2)
    return max(0.0, rated_hours - hours_used * wear_rate)


if __name__ == "__main__":
    for speed in (5, 10, 20):
        print(f"{speed} kt mean, 1000 h used ->", round(remaining_life_hours(speed, 1000)), "h left")
