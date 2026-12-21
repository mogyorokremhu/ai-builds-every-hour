"""Zeller's congruence: day of week for any Gregorian or Julian date, with a self-check."""
import datetime

NAMES = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]


def zeller(year: int, month: int, day: int, gregorian: bool = True) -> str:
    """Return the weekday name; January/February count as months 13/14 of the previous year."""
    if month < 3:
        month += 12
        year -= 1
    k, j = year % 100, year // 100
    if gregorian:
        h = (day + (13 * (month + 1)) // 5 + k + k // 4 + j // 4 + 5 * j) % 7
    else:
        h = (day + (13 * (month + 1)) // 5 + k + k // 4 + 5 + 6 * j) % 7
    return NAMES[h]


if __name__ == "__main__":
    for y, m, d in [(2026, 12, 21), (2000, 1, 1), (1969, 7, 20), (1900, 3, 1)]:
        expected = datetime.date(y, m, d).strftime("%A")
        got = zeller(y, m, d)
        print(f"{y}-{m:02d}-{d:02d}: {got:9s} {'ok' if got == expected else 'MISMATCH'}")
    print("Julian 1582-10-04:", zeller(1582, 10, 4, gregorian=False))
