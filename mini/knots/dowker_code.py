"""Dowker-Thistlethwaite codes: validate and expand to odd/even crossing pairs."""


def pairs(code: list[int]) -> list[tuple[int, int]]:
    """Crossing i is visited at odd label 2i+1 and even label code[i]."""
    return [(2 * i + 1, e) for i, e in enumerate(code)]


def is_valid(code: list[int]) -> bool:
    n = len(code)
    if any(e % 2 or not 2 <= abs(e) <= 2 * n for e in code):
        return False
    return sorted(abs(e) for e in code) == list(range(2, 2 * n + 2, 2))


def writhe_guess(code: list[int]) -> int:
    """Signed entries mark over/under; here just the net sign count (a cheap diagram invariant)."""
    return sum(1 if e > 0 else -1 for e in code)


if __name__ == "__main__":
    trefoil, fig8 = [4, 6, 2], [4, 6, 8, 2]
    for name, c in [("trefoil", trefoil), ("figure-eight", fig8)]:
        assert is_valid(c)
        print(name, pairs(c))
    assert not is_valid([4, 4, 2]) and not is_valid([3, 6, 2])
    print("net sign of [-4, 6, -2]:", writhe_guess([-4, 6, -2]))
