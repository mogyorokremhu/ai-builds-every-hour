"""Pomodoro schedule generator: work/break blocks with a long break every N cycles."""
from datetime import datetime, timedelta


def schedule(start: datetime, cycles: int = 8, work: int = 25, short: int = 5,
             long: int = 20, every: int = 4) -> list[tuple[str, datetime, datetime]]:
    """Return (kind, start, end) blocks."""
    out, t = [], start
    for i in range(1, cycles + 1):
        out.append(("work", t, t + timedelta(minutes=work)))
        t += timedelta(minutes=work)
        brk = long if i % every == 0 else short
        out.append(("long break" if i % every == 0 else "break", t, t + timedelta(minutes=brk)))
        t += timedelta(minutes=brk)
    return out


if __name__ == "__main__":
    for kind, a, b in schedule(datetime(2026, 12, 2, 9, 0)):
        print(f"{a:%H:%M}-{b:%H:%M}  {kind}")
