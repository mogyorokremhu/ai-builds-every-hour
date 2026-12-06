"""XOR tricks: swap without temp, single number, missing number, two singles."""
from functools import reduce
from operator import xor


def xor_swap(a: int, b: int) -> tuple[int, int]:
    a ^= b
    b ^= a
    a ^= b
    return a, b


def single_number(xs: list[int]) -> int:
    """The value appearing once when all others appear twice."""
    return reduce(xor, xs, 0)


def missing_number(xs: list[int], n: int) -> int:
    """xs holds 0..n with one value removed."""
    return reduce(xor, xs, reduce(xor, range(n + 1), 0))


def two_singles(xs: list[int]) -> tuple[int, int]:
    """Two values appear once, the rest twice: split by one differing bit."""
    t = reduce(xor, xs, 0)
    low = t & -t
    a = reduce(xor, (x for x in xs if x & low), 0)
    return tuple(sorted((a, t ^ a)))  # type: ignore[return-value]


if __name__ == "__main__":
    assert xor_swap(5, 9) == (9, 5)
    assert single_number([4, 1, 2, 1, 2]) == 4
    assert missing_number([0, 1, 3, 4, 5], 5) == 2
    assert two_singles([1, 2, 1, 3, 2, 5]) == (3, 5)
    print("swap(5,9) ->", xor_swap(5, 9))
    print("single:", single_number([4, 1, 2, 1, 2]))
    print("missing:", missing_number([0, 1, 3, 4, 5], 5))
    print("two singles:", two_singles([1, 2, 1, 3, 2, 5]))
    print("all ok")
