"""Call changes: a conductor calls pairs of bells to swap, one pair per row."""


def apply_calls(start: tuple[int, ...], calls: list[tuple[int, int]]) -> list[tuple[int, ...]]:
    """Each call '(a, b)' swaps bells a and b, which must be adjacent in the row."""
    rows = [start]
    cur = list(start)
    for a, b in calls:
        i, j = cur.index(a), cur.index(b)
        if abs(i - j) != 1:
            raise ValueError(f"bells {a} and {b} are not adjacent in {cur}")
        cur[i], cur[j] = cur[j], cur[i]
        rows.append(tuple(cur))
    return rows


if __name__ == "__main__":
    for row in apply_calls((1, 2, 3, 4, 5, 6), [(2, 1), (4, 3), (6, 5), (1, 4)]):
        print("".join(map(str, row)))
