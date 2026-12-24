"""Soroban bead sums: a digit 0-9 needs (heaven, earth) = (d // 5, d % 5) beads moved to the bar."""


def beads_for_digit(d: int) -> tuple[int, int]:
    if not 0 <= d <= 9:
        raise ValueError("digit must be 0-9")
    return d // 5, d % 5


def total_beads(n: int) -> int:
    """Beads pushed to the bar to show n."""
    return sum(sum(beads_for_digit(int(c))) for c in str(abs(n)))


def parity_class(n: int) -> str:
    """'even' or 'odd' count of beads in play: handy for spotting a slipped bead."""
    return "even" if total_beads(n) % 2 == 0 else "odd"


if __name__ == "__main__":
    assert beads_for_digit(7) == (1, 2)
    assert total_beads(0) == 0
    assert total_beads(99) == 2 * 5  # each 9 = 1 + 4
    assert total_beads(1234) == 1 + 2 + 3 + 4
    assert parity_class(5) == "odd" and parity_class(11) == "even"
    print("12345 uses", total_beads(12345), "beads;", parity_class(12345))
