"""Subtract by adding the 10's complement (how many abacus users avoid borrowing)."""


def tens_complement(n: int, digits: int) -> int:
    return 10 ** digits - n


def subtract_by_complement(a: int, b: int, digits: int = 6) -> int:
    """a - b for 0 <= b <= a < 10**digits using only addition and dropping the carry-out."""
    if not 0 <= b <= a < 10 ** digits:
        raise ValueError("need 0 <= b <= a < 10**digits")
    total = a + tens_complement(b, digits)
    assert total >= 10 ** digits  # carry-out must happen when b <= a
    return total - 10 ** digits


if __name__ == "__main__":
    for a, b in [(1000, 357), (999999, 999999), (500, 0), (123456, 654)]:
        assert subtract_by_complement(a, b) == a - b
    print(subtract_by_complement(1000, 357), "ok")
