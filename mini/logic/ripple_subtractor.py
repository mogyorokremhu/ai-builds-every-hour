"""Gate-level ripple-borrow subtractor built from XOR/AND/NOT, checked against integer subtraction."""


def full_subtractor(a: int, b: int, bin_: int) -> tuple[int, int]:
    """Return (difference, borrow_out) for a - b - bin_."""
    d = a ^ b ^ bin_
    bout = ((1 - a) & b) | ((1 - (a ^ b)) & bin_)
    return d, bout


def subtract(x: int, y: int, bits: int = 4) -> tuple[int, int]:
    """x - y on `bits` bits. Returns (result mod 2**bits, final borrow)."""
    borrow, out = 0, 0
    for i in range(bits):
        d, borrow = full_subtractor((x >> i) & 1, (y >> i) & 1, borrow)
        out |= d << i
    return out, borrow


if __name__ == "__main__":
    for x in range(16):
        for y in range(16):
            r, b = subtract(x, y)
            assert r == (x - y) % 16 and b == int(x < y), (x, y)
    print("ok")
