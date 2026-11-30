"""Approximate day length (hours) from latitude and day of year."""
import math


def declination(day_of_year: int) -> float:
    """Solar declination in radians (Cooper's formula)."""
    return math.radians(23.44) * math.sin(2 * math.pi * (284 + day_of_year) / 365)


def day_length(lat_deg: float, day_of_year: int) -> float:
    """Hours of daylight; 0 for polar night, 24 for midnight sun."""
    x = -math.tan(math.radians(lat_deg)) * math.tan(declination(day_of_year))
    if x >= 1:
        return 0.0
    if x <= -1:
        return 24.0
    return 24 * math.acos(x) / math.pi


if __name__ == "__main__":
    for lat in (0, 47.5, 60, 70):
        print(f"lat {lat:5}: solstice {day_length(lat, 172):5.2f}h  winter {day_length(lat, 355):5.2f}h")
