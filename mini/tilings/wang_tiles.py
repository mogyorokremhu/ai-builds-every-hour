"""Wang tiles: fill a grid so touching edge colours match, using backtracking."""
import random

# tile = (north, east, south, west) edge colours; this 8-tile set tiles the plane
TILES = [
    (0, 0, 1, 1), (0, 1, 1, 0), (1, 0, 0, 1), (1, 1, 0, 0),
    (0, 0, 0, 0), (1, 1, 1, 1), (0, 1, 0, 1), (1, 0, 1, 0),
]


def fill(rows: int, cols: int, seed: int = 0) -> list[list[int]] | None:
    """Return a grid of tile indices with matching edges, or None if impossible."""
    rng = random.Random(seed)
    grid: list[list[int]] = [[-1] * cols for _ in range(rows)]

    def ok(r: int, c: int, t: int) -> bool:
        n, e, s, w = TILES[t]
        if r and TILES[grid[r - 1][c]][2] != n:
            return False
        if c and TILES[grid[r][c - 1]][1] != w:
            return False
        return True

    def go(k: int) -> bool:
        if k == rows * cols:
            return True
        r, c = divmod(k, cols)
        order = list(range(len(TILES)))
        rng.shuffle(order)
        for t in order:
            if ok(r, c, t):
                grid[r][c] = t
                if go(k + 1):
                    return True
        grid[r][c] = -1
        return False

    return grid if go(0) else None


def verify(grid: list[list[int]]) -> bool:
    for r, row in enumerate(grid):
        for c, t in enumerate(row):
            if c + 1 < len(row) and TILES[t][1] != TILES[row[c + 1]][3]:
                return False
            if r + 1 < len(grid) and TILES[t][2] != TILES[grid[r + 1][c]][0]:
                return False
    return True


def render(grid: list[list[int]]) -> str:
    """Draw each tile as 3x3 characters: edge colour 1 -> '#', 0 -> '.'."""
    out = []
    for row in grid:
        lines = ["", "", ""]
        for t in row:
            n, e, s, w = TILES[t]
            ch = lambda v: "#" if v else "."
            lines[0] += f"+{ch(n)}+"
            lines[1] += f"{ch(w)}o{ch(e)}"
            lines[2] += f"+{ch(s)}+"
        out.extend(lines)
    return "\n".join(out)


if __name__ == "__main__":
    for seed in range(5):
        g = fill(6, 8, seed)
        assert g is not None and verify(g)
    g = fill(4, 5, 7)
    assert g and verify(g)
    print(render(g))
    g[1][1] = (g[1][1] + 1) % len(TILES)
    print("tampered grid still valid:", verify(g))
