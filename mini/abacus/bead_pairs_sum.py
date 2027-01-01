"""Find rod digit pairs that sum to 5 or 10, the moves a soroban user does in one flick."""


def pairs_to(total: int) -> list[tuple[int, int]]:
    """All (a, b) digit pairs with a <= b and a + b == total."""
    return [(a, total - a) for a in range(10) if a <= total - a <= 9]


def flick_kind(a: int, b: int) -> str:
    s = a + b
    return "five-pair" if s == 5 else "ten-pair" if s == 10 else "other"


if __name__ == "__main__":
    assert pairs_to(5) == [(0, 5), (1, 4), (2, 3)]
    assert pairs_to(10) == [(1, 9), (2, 8), (3, 7), (4, 6), (5, 5)]
    assert flick_kind(3, 7) == "ten-pair" and flick_kind(2, 3) == "five-pair" and flick_kind(1, 1) == "other"
    print("five:", pairs_to(5))
    print("ten:", pairs_to(10))
    print("ok")
