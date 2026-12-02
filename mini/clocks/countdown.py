"""Countdown between two timestamps, broken into d/h/m/s."""
from datetime import datetime


def countdown(now: datetime, target: datetime) -> str:
    """Human string for time remaining (or elapsed) from now to target."""
    delta = target - now
    secs = int(delta.total_seconds())
    sign = "in " if secs >= 0 else ""
    suffix = "" if secs >= 0 else " ago"
    secs = abs(secs)
    d, rem = divmod(secs, 86400)
    h, rem = divmod(rem, 3600)
    m, s = divmod(rem, 60)
    return f"{sign}{d}d {h:02d}h {m:02d}m {s:02d}s{suffix}"


if __name__ == "__main__":
    now = datetime(2026, 12, 2, 12, 0, 0)
    for label, t in [("New Year", datetime(2027, 1, 1)), ("Christmas", datetime(2026, 12, 25, 18)),
                     ("Last Halloween", datetime(2026, 10, 31, 20))]:
        print(f"{label:15} {countdown(now, t)}")
