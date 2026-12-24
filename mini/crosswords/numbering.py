"""Number a crossword grid the standard way (a cell starts an across/down entry)."""
GRID = [
    "..#...",
    "...#..",
    "#.....",
    "..#...",
    "...#..",
]


def number_grid(rows: list[str]) -> tuple[dict[tuple[int, int], int], list[tuple[int, str, int]]]:
    """Return ({(r, c): number}, [(number, 'A'|'D', length)]); '#' is a block."""
    h, w = len(rows), len(rows[0])
    open_ = lambda r, c: 0 <= r < h and 0 <= c < w and rows[r][c] != "#"
    nums: dict[tuple[int, int], int] = {}
    entries: list[tuple[int, str, int]] = []
    n = 0
    for r in range(h):
        for c in range(w):
            if not open_(r, c):
                continue
            across = not open_(r, c - 1) and open_(r, c + 1)
            down = not open_(r - 1, c) and open_(r + 1, c)
            if across or down:
                n += 1
                nums[(r, c)] = n
                if across:
                    k = c
                    while open_(r, k):
                        k += 1
                    entries.append((n, "A", k - c))
                if down:
                    k = r
                    while open_(k, c):
                        k += 1
                    entries.append((n, "D", k - r))
    return nums, entries


if __name__ == "__main__":
    nums, entries = number_grid(GRID)
    for r, row in enumerate(GRID):
        print(" ".join(f"{nums[(r, c)]:>2}" if (r, c) in nums else (" #" if ch == "#" else " .") for c, ch in enumerate(row)))
    for n, d, ln in entries:
        print(f"{n}{d}: {ln} letters")
