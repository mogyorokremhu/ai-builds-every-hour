"""Cue sheet: convert a puppet show script into timed cues sorted by start time."""


def cues(script: list[tuple[str, float, float]]):
    """script items are (action, start_seconds, duration); returns sorted (start, end, action) rows."""
    return sorted((s, s + d, a) for a, s, d in script)


def overlaps(rows):
    return [(a, b) for i, a in enumerate(rows) for b in rows[i + 1:] if b[0] < a[1]]


if __name__ == "__main__":
    show = [("bow", 10, 2), ("enter", 0, 3), ("sing", 2.5, 4), ("exit", 12, 1)]
    rows = cues(show)
    for s, e, a in rows:
        print("%5.1f-%5.1f %s" % (s, e, a))
    print("overlaps:", [(a[2], b[2]) for a, b in overlaps(rows)])
