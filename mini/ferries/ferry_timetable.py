"""Ferry timetable: two boats shuttling on one route, departures listed for a day."""


def timetable(first: int, crossing: int, turnaround: int, boats: int, last: int) -> list[tuple[str, str, str]]:
    """Return (time, from, to) departures. Times are minutes after midnight."""
    cycle = 2 * (crossing + turnaround)
    out = []
    for b in range(boats):
        t = first + b * cycle // boats
        side = 0
        while t <= last:
            out.append((t, "North" if side == 0 else "South", "South" if side == 0 else "North"))
            t += crossing + turnaround
            side ^= 1
    return [(f"{t // 60:02d}:{t % 60:02d}", a, b) for t, a, b in sorted(out)]


if __name__ == "__main__":
    rows = timetable(6 * 60, 20, 10, 2, 9 * 60)
    for r in rows:
        print(*r, sep="  ")
    assert rows[0][0] == "06:00" and len(rows) >= 10
