"""ISO-8601 week dates: which years have 53 weeks, and date <-> (year, week, weekday)."""
import datetime


def jan4_weekday(y: int) -> int:
    """Weekday of Jan 4 (Mon=1..Sun=7)."""
    return datetime.date(y, 1, 4).isoweekday()


def weeks_in_year(y: int) -> int:
    """52 or 53, using the p(y) rule (Dec 31 / Jan 1 being Thursday)."""
    def p(yr: int) -> int:
        return (yr + yr // 4 - yr // 100 + yr // 400) % 7
    return 53 if p(y) == 4 or p(y - 1) == 3 else 52


def to_iso(y: int, m: int, d: int) -> tuple[int, int, int]:
    """Convert a Gregorian date to (iso_year, iso_week, iso_weekday) by hand."""
    ordinal = (datetime.date(y, m, d) - datetime.date(y, 1, 1)).days + 1
    wd = datetime.date(y, m, d).isoweekday()
    week = (ordinal - wd + 10) // 7
    if week < 1:
        return y - 1, weeks_in_year(y - 1), wd
    if week > weeks_in_year(y):
        return y + 1, 1, wd
    return y, week, wd


def from_iso(y: int, w: int, wd: int) -> datetime.date:
    """Convert (iso_year, week, weekday) back to a date."""
    start = datetime.date(y, 1, 4) - datetime.timedelta(days=jan4_weekday(y) - 1)
    return start + datetime.timedelta(weeks=w - 1, days=wd - 1)


if __name__ == "__main__":
    for yr in range(1990, 2041):
        assert weeks_in_year(yr) == datetime.date(yr, 12, 28).isocalendar()[1]
    d = datetime.date(2024, 1, 1)
    for _ in range(3000):
        assert to_iso(d.year, d.month, d.day) == tuple(d.isocalendar())
        assert from_iso(*d.isocalendar()) == d
        d += datetime.timedelta(days=1)
    print("53-week years 2000-2040:", [y for y in range(2000, 2041) if weeks_in_year(y) == 53])
    print("2026-12-01 ->", to_iso(2026, 12, 1))
    print("self-checks ok")
