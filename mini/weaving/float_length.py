"""Longest float (skipped-thread run) in a weave, from a draft's interlacement grid."""


def grid_from_pattern(rows: list[str]) -> list[list[int]]:
    """'#' = warp up (1), '.' = weft up (0)."""
    return [[1 if c == "#" else 0 for c in r] for r in rows]


def max_float(grid: list[list[int]]) -> tuple[int, int]:
    """Return (longest warp float, longest weft float) across the cloth."""
    warp = weft = 0
    for row in grid:
        run = 0
        for v in row:
            run = run + 1 if v == 0 else 0
            weft = max(weft, run)
    for x in range(len(grid[0])):
        run = 0
        for row in grid:
            run = run + 1 if row[x] == 1 else 0
            warp = max(warp, run)
    return warp, weft


if __name__ == "__main__":
    satin = ["#....", "..#..", "....#", ".#...", "...#."]
    print("5-end satin floats (warp, weft):", max_float(grid_from_pattern(satin)))
    plain = ["#.#.", ".#.#", "#.#.", ".#.#"]
    print("plain weave floats:", max_float(grid_from_pattern(plain)))
