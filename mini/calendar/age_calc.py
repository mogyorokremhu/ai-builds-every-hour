"""Exact age in years, months and days between two dates (no external libraries)."""
import calendar
import sys
from datetime import date


def age(born: date, today: date) -> tuple[int, int, int]:
    """Return (years, months, days), borrowing days from the month before `today`."""
    if today < born:
        raise ValueError("birth date is in the future")
    years = today.year - born.year
    months = today.month - born.month
    days = today.day - born.day
    if days < 0:
        months -= 1
        pm = today.month - 1 or 12
        py = today.year if today.month > 1 else today.year - 1
        days += calendar.monthrange(py, pm)[1]
    if months < 0:
        years -= 1
        months += 12
    return years, months, days


if __name__ == "__main__":
    born = date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else date(2008, 2, 29)
    today = date.fromisoformat(sys.argv[2]) if len(sys.argv) > 2 else date(2026, 12, 21)
    y, m, d = age(born, today)
    print(f"{born} -> {today}: {y} years, {m} months, {d} days ({(today - born).days} days total)")
