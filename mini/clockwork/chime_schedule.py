"""Strike counts for a clock that chimes the hour (12-hour strike) and the half hour."""


def strikes(hour24: int, minute: int) -> int:
    """Number of strikes at hh:00 (1-12 by hour) or hh:30 (one)."""
    if not (0 <= hour24 < 24 and minute in (0, 30)):
        raise ValueError("expected hour 0-23 and minute 0 or 30")
    if minute == 30:
        return 1
    return hour24 % 12 or 12


def daily_total() -> int:
    return sum(strikes(h, m) for h in range(24) for m in (0, 30))


if __name__ == "__main__":
    print("3:00 ->", strikes(15, 0), "strikes; 0:00 ->", strikes(0, 0))
    print("strikes per day:", daily_total())
