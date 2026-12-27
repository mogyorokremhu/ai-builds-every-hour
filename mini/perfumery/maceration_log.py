"""Track maceration: which days a blend should be shaken and when it is ready."""
from datetime import date, timedelta


def schedule(start: date, weeks: int = 4, shake_every: int = 2) -> dict[str, list[date] | date]:
    """Return shake days and the ready date for a blend started on `start`."""
    if weeks <= 0 or shake_every <= 0:
        raise ValueError("weeks and shake_every must be positive")
    days = weeks * 7
    shakes = [start + timedelta(days=d) for d in range(shake_every, days, shake_every)]
    return {"shake": shakes, "ready": start + timedelta(days=days)}


if __name__ == "__main__":
    s = schedule(date(2026, 12, 27), weeks=2)
    print(len(s["shake"]), "shakes; ready", s["ready"])
