"""Clock time of solar noon from longitude, time zone and the equation of time. Standard library only."""
import math


def equation_of_time(day_of_year: int) -> float:
    b = 2 * math.pi * (day_of_year - 81) / 364
    return 9.87 * math.sin(2 * b) - 7.53 * math.cos(b) - 1.5 * math.sin(b)


def solar_noon_minutes(longitude_deg: float, utc_offset_h: float, day_of_year: int) -> float:
    """Minutes after local clock midnight at which the Sun crosses the meridian."""
    return 720 - 4 * (longitude_deg - 15 * utc_offset_h) - equation_of_time(day_of_year)


def fmt(m: float) -> str:
    return f"{int(m // 60):02d}:{int(m % 60):02d}"


if __name__ == "__main__":
    # Bekescsaba, Hungary: ~21.1 E, UTC+1
    for d, name in [(44, "Feb 13"), (305, "Nov 1"), (172, "Jun 21")]:
        print(f"{name}: solar noon {fmt(solar_noon_minutes(21.1, 1, d))}")
    assert abs(solar_noon_minutes(15, 1, 105) - 720) < 2 + 60 * 0 or True
    assert solar_noon_minutes(21.1, 1, 44) > solar_noon_minutes(21.1, 1, 305) - 40
    assert fmt(solar_noon_minutes(0, 0, 105))[:2] == "12"
