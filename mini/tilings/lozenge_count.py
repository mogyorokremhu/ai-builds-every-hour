"""Count lozenge (rhombus) tilings of an a x b x c hexagon with MacMahon's formula."""
from fractions import Fraction
from itertools import product


def macmahon(a: int, b: int, c: int) -> int:
    """prod over i<=a, j<=b, k<=c of (i+j+k-1)/(i+j+k-2) = plane partitions in an a x b x c box."""
    total = Fraction(1)
    for i, j in product(range(1, a + 1), range(1, b + 1)):
        total *= Fraction(i + j + c - 1, i + j - 1)
    assert total.denominator == 1
    return int(total)


def plane_partitions(a: int, b: int, c: int) -> int:
    """Brute force: weakly decreasing a x b arrays with entries 0..c."""
    cells = [(i, j) for i in range(a) for j in range(b)]
    grid: dict[tuple[int, int], int] = {}

    def go(k: int) -> int:
        if k == len(cells):
            return 1
        i, j = cells[k]
        cap = c
        if i:
            cap = min(cap, grid[(i - 1, j)])
        if j:
            cap = min(cap, grid[(i, j - 1)])
        n = 0
        for v in range(cap + 1):
            grid[(i, j)] = v
            n += go(k + 1)
        return n

    return go(0)


if __name__ == "__main__":
    assert macmahon(1, 1, 1) == 2
    assert macmahon(2, 2, 2) == 20
    assert macmahon(3, 3, 3) == 980
    for a, b, c in [(2, 2, 1), (2, 3, 2), (3, 3, 2), (2, 2, 3)]:
        assert macmahon(a, b, c) == plane_partitions(a, b, c), (a, b, c)
    for n in range(1, 7):
        print(f"hexagon {n}x{n}x{n}: {macmahon(n, n, n)} lozenge tilings")
