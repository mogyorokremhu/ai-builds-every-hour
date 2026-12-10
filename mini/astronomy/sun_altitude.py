"""Noon solar altitude for a latitude and day of year (simple declination model)."""
import math


def declination(day_of_year: int) -> float:
    return -23.44 * math.cos(math.radians(360 / 365 * (day_of_year + 10)))


def noon_altitude(lat: float, day_of_year: int) -> float:
    return 90 - abs(lat - declination(day_of_year))


if __name__ == "__main__":
    for city, lat in [("Békéscsaba", 46.68), ("Oslo", 59.9), ("Quito", -0.2)]:
        print(f"{city:11s} solstice-dec {noon_altitude(lat, 355):6.1f}°  solstice-jun {noon_altitude(lat, 172):6.1f}°")
