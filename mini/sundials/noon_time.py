"""Clock time of solar noon from longitude, time-zone offset and date."""
from equation_of_time import equation_of_time


def solar_noon_minutes(longitude: float, tz_hours: float, day_of_year: int) -> float:
    """Minutes after midnight (standard time) when the sun crosses the meridian."""
    return 720 - 4 * (longitude - 15 * tz_hours) - equation_of_time(day_of_year)


def fmt(minutes: float) -> str:
    m = round(minutes)
    return f"{m // 60:02d}:{m % 60:02d}"


if __name__ == "__main__":
    for day in (21, 172, 355):
        print(f"day {day:3}: Budapest (19.04E, UTC+1) solar noon {fmt(solar_noon_minutes(19.04, 1, day))}")
