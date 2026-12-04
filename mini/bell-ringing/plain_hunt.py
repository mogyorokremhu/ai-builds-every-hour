"""Plain hunt on n bells: swap adjacent pairs, alternating odd/even places."""
import sys


def plain_hunt(n: int = 6) -> list[tuple[int, ...]]:
    """Return the rows of plain hunt from rounds until rounds returns."""
    row = tuple(range(1, n + 1))
    rows = [row]
    for step in range(2 * n):
        start = step % 2  # 0: swap (1,2)(3,4)...  1: swap (2,3)(4,5)...
        r = list(row)
        for i in range(start, n - 1, 2):
            r[i], r[i + 1] = r[i + 1], r[i]
        row = tuple(r)
        rows.append(row)
        if row == rows[0]:
            break
    return rows


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    for r in plain_hunt(n):
        print(" ".join(map(str, r)))
