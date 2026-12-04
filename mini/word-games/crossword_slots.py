"""Find across/down word slots in a crossword grid ('#' = block, '.' = open)."""
from __future__ import annotations

GRID = ["..#...", "..#...", "......", "...#..", "...#.."]


def slots(grid: list[str], min_len: int = 2) -> list[tuple[str, int, int, int]]:
    """Return (direction, row, col, length) for each slot."""
    out = []
    rows, cols = len(grid), len(grid[0])
    for r in range(rows):
        c = 0
        while c < cols:
            if grid[r][c] != "#":
                s = c
                while c < cols and grid[r][c] != "#":
                    c += 1
                if c - s >= min_len:
                    out.append(("A", r, s, c - s))
            else:
                c += 1
    for c in range(cols):
        r = 0
        while r < rows:
            if grid[r][c] != "#":
                s = r
                while r < rows and grid[r][c] != "#":
                    r += 1
                if r - s >= min_len:
                    out.append(("D", s, c, r - s))
            else:
                r += 1
    return out


if __name__ == "__main__":
    sl = slots(GRID)
    for s in sl:
        print(s)
    assert ("A", 2, 0, 6) in sl and ("D", 0, 0, 5) in sl
    print("ok")
