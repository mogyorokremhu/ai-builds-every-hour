"""Check a crossword grid for 180-degree rotational symmetry and connectivity."""
from collections import deque


def is_symmetric(rows: list[str]) -> bool:
    h, w = len(rows), len(rows[0])
    return all((rows[r][c] == "#") == (rows[h - 1 - r][w - 1 - c] == "#") for r in range(h) for c in range(w))


def is_connected(rows: list[str]) -> bool:
    cells = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch != "#"}
    if not cells:
        return True
    start = next(iter(cells))
    seen, q = {start}, deque([start])
    while q:
        r, c = q.popleft()
        for n in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if n in cells and n not in seen:
                seen.add(n)
                q.append(n)
    return seen == cells


def has_short_runs(rows: list[str], minimum: int = 3) -> bool:
    """True if any across/down run of open cells is shorter than `minimum` (but longer than 1)."""
    lines = list(rows) + ["".join(col) for col in zip(*rows)]
    return any(0 < len(run) < minimum for line in lines for run in line.split("#") if run)


if __name__ == "__main__":
    g = ["...#...", "...#...", ".......", "#.....#", ".......", "...#...", "...#..."]
    print("symmetric:", is_symmetric(g), "connected:", is_connected(g), "short runs:", has_short_runs(g))
