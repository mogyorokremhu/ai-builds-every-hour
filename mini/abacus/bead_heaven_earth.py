"""Split a rod digit into heaven beads (worth 5) and earth beads (worth 1) on a soroban."""


def split_digit(d: int) -> tuple[int, int]:
    """Return (heaven beads down, earth beads up) for digit 0-9."""
    if not 0 <= d <= 9:
        raise ValueError("digit must be 0-9")
    return d // 5, d % 5


def split_number(n: int) -> list[tuple[int, int]]:
    """Per-rod (heaven, earth) pairs, most significant rod first."""
    return [split_digit(int(c)) for c in str(n)]


if __name__ == "__main__":
    print(split_number(2907))  # [(0, 2), (1, 4), (0, 0), (1, 2)]
