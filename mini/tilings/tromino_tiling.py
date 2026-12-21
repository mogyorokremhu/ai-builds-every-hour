"""Tile a 2^n x 2^n board with one missing cell using L-trominoes (divide and conquer)."""


def tile(n: int, hole: tuple[int, int]) -> list[list[int]]:
    """Return a grid of tromino ids (0 marks the hole) for a 2^n board."""
    size = 1 << n
    grid = [[-1] * size for _ in range(size)]
    grid[hole[0]][hole[1]] = 0
    counter = [0]

    def solve(r: int, c: int, s: int, hr: int, hc: int) -> None:
        if s == 1:
            return
        counter[0] += 1
        tid = counter[0]
        h = s // 2
        centres = [(r + h - 1, c + h - 1), (r + h - 1, c + h), (r + h, c + h - 1), (r + h, c + h)]
        for q, (qr, qc) in enumerate(centres):
            top, left = q < 2, q % 2 == 0
            r0 = r if top else r + h
            c0 = c if left else c + h
            if r0 <= hr < r0 + h and c0 <= hc < c0 + h:
                solve(r0, c0, h, hr, hc)  # quadrant that already holds the hole
            else:
                grid[qr][qc] = tid  # the central tromino covers this quadrant's corner
                solve(r0, c0, h, qr, qc)

    solve(0, 0, size, *hole)
    return grid


def check(grid: list[list[int]]) -> int:
    """Verify every id appears exactly 3 times; return the tromino count."""
    counts: dict[int, int] = {}
    for row in grid:
        for v in row:
            assert v != -1, "uncovered cell"
            if v:
                counts[v] = counts.get(v, 0) + 1
    assert all(k == 3 for k in counts.values())
    return len(counts)


if __name__ == "__main__":
    for n in range(1, 6):
        size = 1 << n
        g = tile(n, (size // 3, size - 1 - size // 4))
        t = check(g)
        assert t == (size * size - 1) // 3
        print(f"{size}x{size}: {t} trominoes")
    for row in tile(3, (2, 5)):
        print(" ".join(f"{v:2d}" for v in row))
