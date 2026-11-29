"""Locker/bulb toggling puzzle: bulb i ends on iff i is a perfect square."""
from math import isqrt


def simulate(n: int) -> list[int]:
    """Toggle every k-th bulb for k = 1..n; return the bulbs left on."""
    bulbs = [False] * (n + 1)
    for k in range(1, n + 1):
        for i in range(k, n + 1, k):
            bulbs[i] = not bulbs[i]
    return [i for i in range(1, n + 1) if bulbs[i]]


def count_on(n: int) -> int:
    """Closed form: floor(sqrt(n))."""
    return isqrt(n)


if __name__ == "__main__":
    on = simulate(100)
    print("on after 100 rounds:", on)
    assert on == [k * k for k in range(1, 11)]
    for n in (1, 10, 99, 1000):
        assert len(simulate(n)) == count_on(n)
    print("count matches isqrt(n)")
