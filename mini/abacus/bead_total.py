"""Total beads standing against the bar for a number (soroban: 1 heaven bead + 4 earth beads per rod)."""


def rod_beads(d: int) -> int:
    """Beads pushed to the bar for digit d: heaven bead counts 1 if d>=5, plus d%5 earth beads."""
    return (1 if d >= 5 else 0) + d % 5


def total_beads(n: int) -> int:
    return sum(rod_beads(int(c)) for c in str(n))


def max_digit_for_beads(k: int) -> int:
    """Largest digit using at most k beads (k in 0..5)."""
    return max(d for d in range(10) if rod_beads(d) <= k)


if __name__ == "__main__":
    print(total_beads(2026), total_beads(99999))
    assert [rod_beads(d) for d in range(10)] == [0, 1, 2, 3, 4, 1, 2, 3, 4, 5]
    assert total_beads(0) == 0
    assert total_beads(99) == 10
    assert max_digit_for_beads(4) == 8 and max_digit_for_beads(5) == 9
    print("ok")
