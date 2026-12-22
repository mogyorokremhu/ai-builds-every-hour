"""Work backwards from a serving time to a bake-day schedule."""
import sys
from datetime import datetime, timedelta

STEPS = [("Mix + autolyse", 60), ("Bulk fermentation", 270), ("Shape + bench rest", 30),
         ("Final proof", 90), ("Preheat oven", 45), ("Bake", 45), ("Cool", 60)]


def schedule(serve: datetime) -> list[tuple[str, datetime]]:
    """Return (step, start time) pairs ending at the serve time."""
    t = serve
    out = []
    for name, mins in reversed(STEPS):
        t -= timedelta(minutes=mins)
        out.append((name, t))
    return list(reversed(out))


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "18:00"
    h, m = map(int, arg.split(":"))
    serve = datetime(2026, 1, 1, h, m)
    for name, t in schedule(serve):
        print(f"{t:%H:%M}  {name}")
    print(f"{serve:%H:%M}  Serve")
