"""Lead-end rows of plain hunt on n bells and the bell that is at the back at each lead end."""


def hunt_rows(n: int) -> list[tuple[int, ...]]:
    row = tuple(range(1, n + 1))
    rows = [row]
    for k in range(2 * n):
        lst = list(row)
        for i in range(k % 2 == 0 and 0 or 1, n - 1, 2):
            lst[i], lst[i + 1] = lst[i + 1], lst[i]
        row = tuple(lst)
        rows.append(row)
    return rows


def lead_ends(n: int) -> list[tuple[int, ...]]:
    """Rows at positions 0, 2n, ... of the course (every row when the lead is 2n rows)."""
    rows = hunt_rows(n)
    return [r for i, r in enumerate(rows) if i % (2 * n) == 0]


if __name__ == "__main__":
    le = lead_ends(4)
    assert le[0] == (1, 2, 3, 4)
    assert len(hunt_rows(4)) == 9
    assert hunt_rows(4)[8] == (1, 2, 3, 4)
    print(le)
