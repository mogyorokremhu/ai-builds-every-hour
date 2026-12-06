"""Equation of time (sundial minus clock time) by day of year."""
import math


def equation_of_time(day_of_year: int) -> float:
    """Approximate equation of time in minutes (Spencer-style two-term fit)."""
    b = 2 * math.pi * (day_of_year - 81) / 364
    return 9.87 * math.sin(2 * b) - 7.53 * math.cos(b) - 1.5 * math.sin(b)


if __name__ == "__main__":
    for d, name in ((44, "mid Feb"), (105, "mid Apr"), (195, "mid Jul"), (305, "early Nov")):
        print(f"day {d:3} ({name:10}) sundial vs clock: {equation_of_time(d):+6.1f} min")
