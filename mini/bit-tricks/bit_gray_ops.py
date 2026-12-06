"""Gray code arithmetic: increment in Gray space, neighbours, and the ruler sequence."""


def to_gray(n: int) -> int:
    return n ^ (n >> 1)


def from_gray(g: int) -> int:
    n = 0
    while g:
        n ^= g
        g >>= 1
    return n


def gray_next(g: int) -> int:
    """Next Gray code, computed without converting back to binary."""
    if bin(g).count("1") % 2 == 0:  # even parity: flip lowest bit
        return g ^ 1
    low = g & -g  # odd parity: flip the bit left of the lowest set bit
    return g ^ (low << 1)


def ruler(bits: int) -> list[int]:
    """Position of the bit that flips at each step (ruler sequence)."""
    out, g = [], 0
    for _ in range((1 << bits) - 1):
        n = gray_next(g)
        out.append((g ^ n).bit_length() - 1)
        g = n
    return out


if __name__ == "__main__":
    g = 0
    for i in range(1, 64):
        g = gray_next(g)
        assert g == to_gray(i), (i, g)
        assert from_gray(g) == i
    print("gray_next matches to_gray for 1..63")
    print("ruler(4):", ruler(4))
