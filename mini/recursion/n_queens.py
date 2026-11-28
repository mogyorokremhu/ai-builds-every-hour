"""Recursive N-Queens solver (backtracking). Run with no args for demo + self-check."""
from __future__ import annotations


def solve(n: int) -> list[list[int]]:
    """Return all solutions as lists where index=row and value=column."""
    out: list[list[int]] = []

    def place(row: int, cols: list[int]) -> None:
        if row == n:
            out.append(cols[:])
            return
        for c in range(n):
            if all(c != k and abs(c - k) != row - i for i, k in enumerate(cols)):
                cols.append(c)
                place(row + 1, cols)
                cols.pop()

    place(0, [])
    return out


if __name__ == "__main__":
    counts = {n: len(solve(n)) for n in range(1, 9)}
    print(counts)
    assert counts == {1: 1, 2: 0, 3: 0, 4: 2, 5: 10, 6: 4, 7: 40, 8: 92}
    for r in solve(4)[0]:
        print("".join("Q" if i == r else "." for i in range(4)))
    print("ok")
