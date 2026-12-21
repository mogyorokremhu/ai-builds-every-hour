"""Read a rod's value from its beads: heaven bead = 5, earth beads = 1 each (soroban: 1 heaven, 4 earth)."""


def rod_value(heaven_down: int, earth_up: int) -> int:
    """heaven_down in {0,1} (1 = bead pushed to the beam), earth_up in 0..4 beads pushed up."""
    if heaven_down not in (0, 1) or not 0 <= earth_up <= 4:
        raise ValueError("invalid soroban rod state")
    return heaven_down * 5 + earth_up


def beads_for_digit(d: int) -> tuple[int, int]:
    """Inverse: digit 0-9 -> (heaven_down, earth_up)."""
    if not 0 <= d <= 9:
        raise ValueError("digit out of range")
    return d // 5, d % 5


def number_value(rods: list[tuple[int, int]]) -> int:
    n = 0
    for h, e in rods:
        n = n * 10 + rod_value(h, e)
    return n


if __name__ == "__main__":
    for d in range(10):
        assert rod_value(*beads_for_digit(d)) == d
    rods = [beads_for_digit(int(c)) for c in "40729"]
    assert number_value(rods) == 40729
    print("rods for 40729:", rods)
    print("ok")
