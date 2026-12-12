"""Succession sowing schedule: repeated sowings every N days within a season."""
from datetime import date, timedelta


def schedule(first: date, last: date, interval_days: int) -> list[date]:
    """Sowing dates from `first` up to `last` inclusive."""
    if interval_days <= 0:
        raise ValueError("interval must be positive")
    out, d = [], first
    while d <= last:
        out.append(d)
        d += timedelta(days=interval_days)
    return out


if __name__ == "__main__":
    for crop, step in (("lettuce", 14), ("radish", 7), ("beans", 21)):
        dates = schedule(date(2027, 4, 15), date(2027, 8, 1), step)
        print(f"{crop:8s} every {step:2d} d: {len(dates)} sowings, last {dates[-1]}")
