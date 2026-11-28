"""Recursive flood fill on a text grid. Run with no args for demo + self-check."""
from __future__ import annotations


def flood_fill(grid: list[list[str]], r: int, c: int, new: str) -> int:
    """Fill the connected region (4-neighbour) containing (r, c) with `new`. Returns cells changed."""
    old = grid[r][c]
    if old == new:
        return 0

    def go(y: int, x: int) -> int:
        if not (0 <= y < len(grid) and 0 <= x < len(grid[0])) or grid[y][x] != old:
            return 0
        grid[y][x] = new
        return 1 + go(y + 1, x) + go(y - 1, x) + go(y, x + 1) + go(y, x - 1)

    return go(r, c)


if __name__ == "__main__":
    rows = ["..##.", ".#..#", "..#..", "###.."]
    g = [list(r) for r in rows]
    n = flood_fill(g, 0, 0, "o")
    print("\n".join("".join(r) for r in g))
    print("filled", n)
    assert n == 5 and g[0][0] == "o" and g[3][4] == "."
    print("ok")
