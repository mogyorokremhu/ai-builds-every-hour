"""Total distance each bell travels (sum of place changes) in a plain hunt."""


def plain_hunt(n: int) -> list[tuple[int, ...]]:
    """All rows of plain hunt on n bells until rounds returns."""
    row = tuple(range(1, n + 1))
    rows = [row]
    while True:
        lst = list(row)
        start = 0 if len(rows) % 2 else 1
        for i in range(start, n - 1, 2):
            lst[i], lst[i + 1] = lst[i + 1], lst[i]
        row = tuple(lst)
        rows.append(row)
        if row == rows[0]:
            return rows


def travel(rows: list[tuple[int, ...]]) -> dict[int, int]:
    """Sum of absolute place changes per bell between consecutive rows."""
    out = {b: 0 for b in rows[0]}
    for a, b in zip(rows, rows[1:]):
        for bell in a:
            out[bell] += abs(a.index(bell) - b.index(bell))
    return out


if __name__ == "__main__":
    print(travel(plain_hunt(6)))
