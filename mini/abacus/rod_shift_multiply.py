"""Multiply by 10^k, 5 and 25 with simple rod shifts instead of full multiplication."""


def shift_rods(rods: list[int], k: int) -> list[int]:
    """Multiply by 10**k by sliding every digit k rods left (zeros enter on the right)."""
    if k < 0:
        raise ValueError("k must be >= 0")
    return rods + [0] * k


def times_five(n: int) -> int:
    """n * 5 as 'shift one rod then halve' (n*10/2)."""
    return (n * 10) // 2


def times_twentyfive(n: int) -> int:
    """n * 25 as 'shift two rods then quarter' (n*100/4)."""
    return (n * 100) // 4


if __name__ == "__main__":
    assert shift_rods([1, 2, 3], 2) == [1, 2, 3, 0, 0]
    for n in (0, 7, 84, 1001):
        assert times_five(n) == n * 5
        assert times_twentyfive(n) == n * 25
    print("84 * 25 =", times_twentyfive(84))
