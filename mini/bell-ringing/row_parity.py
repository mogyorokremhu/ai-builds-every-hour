"""Classify a row as even or odd by counting inversions."""


def inversions(row: tuple[int, ...]) -> int:
    """Number of out-of-order pairs."""
    return sum(1 for i in range(len(row)) for j in range(i + 1, len(row)) if row[i] > row[j])


def parity(row: tuple[int, ...]) -> str:
    """'even' or 'odd' permutation."""
    return "even" if inversions(row) % 2 == 0 else "odd"


if __name__ == "__main__":
    for r in [(1, 2, 3, 4), (2, 1, 3, 4), (2, 1, 4, 3), (4, 3, 2, 1)]:
        print(r, inversions(r), parity(r))
