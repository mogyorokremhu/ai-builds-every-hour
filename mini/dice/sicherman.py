"""Sicherman dice: a non-standard pair of d6 with the same sum distribution as two normal d6."""
from collections import Counter
from itertools import product

STANDARD = (1, 2, 3, 4, 5, 6)
A = (1, 2, 2, 3, 3, 4)
B = (1, 3, 4, 5, 6, 8)


def sums(a, b) -> Counter:
    return Counter(x + y for x, y in product(a, b))


def main() -> None:
    std, sich = sums(STANDARD, STANDARD), sums(A, B)
    for total in range(2, 13):
        print(f"{total:2d} {'#' * std[total]:<6s} {'#' * sich[total]}")
    assert std == sich
    print("Sicherman dice match standard 2d6 sums: ok")


if __name__ == "__main__":
    main()
