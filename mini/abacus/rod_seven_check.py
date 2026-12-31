"""Divisibility by 7 and 13 read off the rods in groups of three (the 1001 trick)."""


def groups_of_three(n: int) -> list[int]:
    """Split n into 3-digit groups, least significant first."""
    out = []
    while n:
        out.append(n % 1000)
        n //= 1000
    return out or [0]


def alternating_sum(n: int) -> int:
    """Alternating sum of the 3-digit groups; congruent to n mod 7, 11 and 13."""
    return sum(g if i % 2 == 0 else -g for i, g in enumerate(groups_of_three(n)))


def divisible(n: int, d: int) -> bool:
    return alternating_sum(n) % d == 0


if __name__ == "__main__":
    assert groups_of_three(1234567) == [567, 234, 1]
    assert alternating_sum(1234567) == 567 - 234 + 1
    for n in range(0, 20000, 37):
        for d in (7, 11, 13):
            assert divisible(n, d) == (n % d == 0)
    print("91 * 123 =", 91 * 123, "divisible by 7:", divisible(91 * 123, 7), "by 13:", divisible(91 * 123, 13))
    print("ok")
