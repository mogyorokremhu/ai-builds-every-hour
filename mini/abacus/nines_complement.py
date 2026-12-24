"""Nines' complement and the 'add the complement, drop the carry' trick used on rod abacuses."""


def nines_complement(n: int, rods: int) -> int:
    """Complement of n on `rods` rods: every digit d becomes 9-d."""
    if not 0 <= n < 10 ** rods:
        raise ValueError("number does not fit on the rods")
    return 10 ** rods - 1 - n


def subtract_end_around(a: int, b: int, rods: int) -> int:
    """a - b (a >= b) by adding the 9's complement of b and doing the end-around carry."""
    total = a + nines_complement(b, rods)
    if total == 10 ** rods - 1:  # all nines = 'negative zero': a == b
        return 0
    if total >= 10 ** rods:  # a carry fell off the left rod: add it back on the right
        total = total - 10 ** rods + 1
    return total


if __name__ == "__main__":
    assert nines_complement(342, 4) == 9657
    assert subtract_end_around(8000, 1234, 4) == 6766
    assert subtract_end_around(500, 500, 4) == 0
    for a, b in [(999, 1), (4321, 1234), (70, 69)]:
        assert subtract_end_around(a, b, 5) == a - b
    print("342 -> 9657 on 4 rods; 8000 - 1234 =", subtract_end_around(8000, 1234, 4))
