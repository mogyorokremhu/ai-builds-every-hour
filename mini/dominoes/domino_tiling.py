"""Count domino tilings of an m x n board (broken-profile DP); 8x8 -> 12988816."""
import sys
from functools import lru_cache


def tilings(rows: int, cols: int) -> int:
    if (rows * cols) % 2:
        return 0

    @lru_cache(maxsize=None)
    def go(pos: int, mask: int) -> int:
        # mask: bit i set = cell pos+i already covered
        if pos == rows * cols:
            return 1 if mask == 0 else 0
        if mask & 1:
            return go(pos + 1, mask >> 1)
        total = 0
        r, c = divmod(pos, cols)
        if c + 1 < cols and not mask & 2:
            total += go(pos + 1, (mask >> 1) | 1)
        if r + 1 < rows:
            total += go(pos + 1, (mask >> 1) | (1 << (cols - 1)))
        return total

    return go(0, 0)


def main() -> None:
    m = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    print(f"{m}x{n}: {tilings(m, n)} tilings")


if __name__ == "__main__":
    main()
