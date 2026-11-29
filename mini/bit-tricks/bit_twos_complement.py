"""Two's complement helpers: sign-extend, negate, abs without branches, width conversion."""


def to_signed(x: int, bits: int) -> int:
    """Interpret the low `bits` bits of x as a signed integer."""
    x &= (1 << bits) - 1
    return x - (1 << bits) if x >> (bits - 1) else x


def to_unsigned(x: int, bits: int) -> int:
    """Encode a signed int as an unsigned `bits`-bit pattern."""
    return x & ((1 << bits) - 1)


def negate(x: int, bits: int) -> int:
    """Two's complement negation: invert and add one."""
    return (~x + 1) & ((1 << bits) - 1)


def branchless_abs(x: int, bits: int) -> int:
    """abs() via sign mask: (x ^ m) - m where m is all ones for negatives."""
    s = to_signed(x, bits)
    m = s >> (bits - 1)  # -1 or 0 (arithmetic shift in Python)
    return (s ^ m) - m


def sign_extend(x: int, from_bits: int, to_bits: int) -> int:
    """Widen a from_bits pattern to a to_bits pattern keeping the value."""
    return to_unsigned(to_signed(x, from_bits), to_bits)


if __name__ == "__main__":
    assert to_signed(0xFF, 8) == -1
    assert to_signed(0x7F, 8) == 127
    assert negate(1, 8) == 0xFF
    assert negate(0x80, 8) == 0x80  # the famous INT_MIN fixed point
    assert branchless_abs(to_unsigned(-5, 8), 8) == 5
    assert sign_extend(0xF0, 8, 16) == 0xFFF0
    for v in (-128, -1, 0, 1, 127):
        print(f"{v:5d} -> {to_unsigned(v, 8):08b}")
    print("ok")
