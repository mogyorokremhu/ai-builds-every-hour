"""Remainder mod 3, 9 and 11 straight from the rods (digit sums and alternating sums)."""


def mod3(n: int) -> int:
    return sum(map(int, str(n))) % 3


def mod9(n: int) -> int:
    return sum(map(int, str(n))) % 9


def mod11(n: int) -> int:
    """Alternating digit sum from the rightmost rod."""
    s = 0
    for i, c in enumerate(reversed(str(n))):
        s += int(c) * (1 if i % 2 == 0 else -1)
    return s % 11


if __name__ == "__main__":
    for n in (0, 7, 99, 12345, 918273645, 2026):
        assert mod3(n) == n % 3 and mod9(n) == n % 9 and mod11(n) == n % 11, n
    print(mod9(2026), mod11(2026))
    print("ok")
