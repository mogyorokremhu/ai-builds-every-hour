"""Cron expression parser (5 fields: * , - / and names) with next-run computation."""
from datetime import datetime, timedelta

RANGES = [(0, 59), (0, 23), (1, 31), (1, 12), (0, 6)]
NAMES = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "may": 5, "jun": 6, "jul": 7, "aug": 8, "sep": 9,
         "oct": 10, "nov": 11, "dec": 12, "sun": 0, "mon": 1, "tue": 2, "wed": 3, "thu": 4, "fri": 5, "sat": 6}


def _val(tok: str) -> int:
    return NAMES.get(tok.lower(), None) if tok.lower() in NAMES else int(tok)


def parse_field(field: str, lo: int, hi: int) -> set[int]:
    out: set[int] = set()
    for part in field.split(","):
        rng, _, step = part.partition("/")
        step_n = int(step) if step else 1
        if rng == "*":
            a, b = lo, hi
        elif "-" in rng:
            x, y = rng.split("-")
            a, b = _val(x), _val(y)
        else:
            a = _val(rng)
            b = hi if step else a
        if not (lo <= a <= hi and lo <= b <= hi and a <= b and step_n > 0):
            raise ValueError(f"bad field {field!r}")
        out.update(range(a, b + 1, step_n))
    return out


def parse(expr: str) -> list[set[int]]:
    fields = expr.split()
    if len(fields) != 5:
        raise ValueError("need 5 fields")
    return [parse_field(f, lo, hi) for f, (lo, hi) in zip(fields, RANGES)]


def next_run(expr: str, after: datetime) -> datetime:
    mi, h, dom, mon, dow = parse(expr)
    t = after.replace(second=0, microsecond=0) + timedelta(minutes=1)
    for _ in range(60 * 24 * 366 * 5):
        if (t.minute in mi and t.hour in h and t.month in mon and t.day in dom
                and (t.weekday() + 1) % 7 in dow):
            return t
        t += timedelta(minutes=1)
    raise ValueError("no run within 5 years")


if __name__ == "__main__":
    base = datetime(2026, 12, 2, 17, 29)
    assert parse_field("*/15", 0, 59) == {0, 15, 30, 45}
    assert parse_field("1-5", 0, 6) == {1, 2, 3, 4, 5}
    assert parse_field("mon-fri", 0, 6) == {1, 2, 3, 4, 5}
    assert next_run("30 17 * * *", base) == datetime(2026, 12, 2, 17, 30)
    assert next_run("0 9 * * mon", base) == datetime(2026, 12, 7, 9, 0)
    assert next_run("0 0 1 jan *", base) == datetime(2027, 1, 1, 0, 0)
    for e in ("* * * *", "60 * * * *", "*/0 * * * *"):
        try:
            parse(e)
            raise SystemExit("should fail: " + e)
        except ValueError:
            pass
    print("cron ok")
