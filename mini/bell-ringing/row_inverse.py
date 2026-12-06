"""Row inverses and orders: treat each row as a permutation of the bells."""


def inverse(row: tuple[int, ...]) -> tuple[int, ...]:
    """Inverse permutation: inv[bell-1] = place (1-based) the bell occupies."""
    inv = [0] * len(row)
    for place, bell in enumerate(row, 1):
        inv[bell - 1] = place
    return tuple(inv)


def compose(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    """Apply permutation a, then b (row a re-ordered by row b)."""
    return tuple(a[x - 1] for x in b)


def order(row: tuple[int, ...]) -> int:
    """Number of times the row must be applied to return to rounds."""
    rounds = tuple(range(1, len(row) + 1))
    cur, n = row, 1
    while cur != rounds:
        cur = compose(cur, row)
        n += 1
    return n


if __name__ == "__main__":
    r = (2, 4, 1, 3, 6, 5)
    print("row", r, "inverse", inverse(r), "order", order(r))
