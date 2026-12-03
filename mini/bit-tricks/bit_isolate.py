"""Isolate, clear and smear bits: x & -x, x & (x-1), x ^ (x-1) and friends."""


def lowest_set(x: int) -> int:
    return x & -x


def clear_lowest(x: int) -> int:
    return x & (x - 1)


def mask_to_lowest(x: int) -> int:
    """Ones up to and including the lowest set bit."""
    return x ^ (x - 1)


def smear_right(x: int) -> int:
    """Propagate the highest set bit down to bit 0."""
    s = 1
    while x >> s:
        x |= x >> s
        s <<= 1
    return x


def highest_set(x: int) -> int:
    return (smear_right(x) + 1) >> 1 if x else 0


if __name__ == "__main__":
    for v in (0b101000, 0b1, 0b110110, 1 << 40):
        assert lowest_set(v) == 1 << (v & -v).bit_length() - 1
        assert highest_set(v) == 1 << (v.bit_length() - 1)
        assert clear_lowest(v) == v - lowest_set(v)
        print(f"{v:>14b} low={lowest_set(v):b} high={highest_set(v):b} mask={mask_to_lowest(v):b}")
    assert highest_set(0) == 0
    print("ok")
