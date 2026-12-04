"""Check a touch for truth (no repeated row) and whether it is a full extent."""
from math import factorial

from plain_hunt import plain_hunt


def is_true(rows: list[tuple[int, ...]]) -> bool:
    """A touch is true when no row appears twice (the final rounds excluded)."""
    body = rows[:-1] if rows[0] == rows[-1] else rows
    return len(set(body)) == len(body)


def is_extent(rows: list[tuple[int, ...]]) -> bool:
    n = len(rows[0])
    body = rows[:-1] if rows[0] == rows[-1] else rows
    return is_true(rows) and len(set(body)) == factorial(n)


if __name__ == "__main__":
    for n in (3, 4, 5, 6):
        rows = plain_hunt(n)
        print(f"{n} bells: {len(rows) - 1} changes, true={is_true(rows)}, extent={is_extent(rows)}")
