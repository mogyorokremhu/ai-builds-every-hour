"""Share of beads pushed to the bar versus the beads the rods hold in total."""


def bead_ratio(n: int, rods: int | None = None, beads_per_rod: int = 5) -> float:
    """Beads at the bar for n (heaven = 1 if digit>=5, earth = digit%5) over rods*beads_per_rod."""
    digits = [int(c) for c in str(n)]
    rods = rods or len(digits)
    if rods < len(digits):
        raise ValueError("not enough rods")
    active = sum((d >= 5) + d % 5 for d in digits)
    return active / (rods * beads_per_rod)


if __name__ == "__main__":
    assert bead_ratio(0, 1) == 0
    assert abs(bead_ratio(5, 1) - 0.2) < 1e-12
    assert abs(bead_ratio(99, 2) - 1.0) < 1e-12
    print("ok", bead_ratio(1234, 6))
