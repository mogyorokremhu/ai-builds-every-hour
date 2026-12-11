"""Trace a bell's place (position) through plain hunt, one number per row."""


def plain_hunt_rows(n: int) -> list[tuple[int, ...]]:
    """Plain hunt on n (even) bells: swap pairs (1,2),(3,4).. then (2,3),(4,5).. alternately."""
    row = list(range(1, n + 1))
    rows = [tuple(row)]
    for step in range(2 * n):
        start = step % 2
        for i in range(start, n - 1, 2):
            row[i], row[i + 1] = row[i + 1], row[i]
        rows.append(tuple(row))
        if tuple(row) == rows[0]:
            break
    return rows


def places(bell: int, n: int) -> list[int]:
    """Place (1-based) the bell occupies in every row of plain hunt."""
    return [r.index(bell) + 1 for r in plain_hunt_rows(n)]


if __name__ == "__main__":
    for b in (1, 3, 6):
        print(b, places(b, 6))
