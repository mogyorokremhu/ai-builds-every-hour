"""Gregorian leap-year rule, next leap year and day-of-year counts.
Usage: python leap_year.py [year]"""
import sys
from datetime import date


def is_leap(y: int) -> bool:
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def next_leap(y: int) -> int:
    y += 1
    while not is_leap(y):
        y += 1
    return y


def day_of_year(y: int, m: int, d: int) -> int:
    return (date(y, m, d) - date(y, 1, 1)).days + 1


if __name__ == "__main__":
    y = int(sys.argv[1]) if len(sys.argv) > 1 else date.today().year
    print(f"{y}: {'leap' if is_leap(y) else 'common'} year, {366 if is_leap(y) else 365} days")
    print(f"next leap year: {next_leap(y)}")
    print(f"Dec 31 is day {day_of_year(y, 12, 31)}")
