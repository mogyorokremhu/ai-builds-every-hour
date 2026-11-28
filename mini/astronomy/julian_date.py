"""Julian date and day-of-week conversions (standard library only)."""


def julian_date(y: int, m: int, d: float) -> float:
    """Julian date for a Gregorian calendar date (d may be fractional)."""
    if m <= 2:
        y -= 1
        m += 12
    a = y // 100
    b = 2 - a + a // 4
    return int(365.25 * (y + 4716)) + int(30.6001 * (m + 1)) + d + b - 1524.5


def weekday(y: int, m: int, d: int) -> str:
    names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    return names[int(julian_date(y, m, d) + 0.5) % 7]


if __name__ == "__main__":
    assert julian_date(2000, 1, 1.5) == 2451545.0
    print("J2000 =", julian_date(2000, 1, 1.5))
    print("2026-11-28 JD =", julian_date(2026, 11, 28))
    print("2026-11-28 is a", weekday(2026, 11, 28))
