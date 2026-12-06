"""Arithmetic with shifts and adds: multiply by constants, Russian peasant, division."""


def mul_const(x: int, c: int) -> tuple[int, str]:
    """Multiply x by c >= 0 using only shifts/adds; returns (result, recipe)."""
    parts = [f"(x<<{i})" for i in range(c.bit_length()) if c >> i & 1]
    return sum(x << i for i in range(c.bit_length()) if c >> i & 1), " + ".join(parts) or "0"


def peasant_mul(a: int, b: int) -> int:
    r = 0
    while b:
        if b & 1:
            r += a
        a <<= 1
        b >>= 1
    return r


def shift_divmod(n: int, d: int) -> tuple[int, int]:
    """Restoring long division, one bit at a time."""
    q = r = 0
    for i in range(n.bit_length() - 1, -1, -1):
        r = (r << 1) | (n >> i & 1)
        if r >= d:
            r -= d
            q |= 1 << i
    return q, r


def div3(n: int) -> int:
    """n // 3 via multiply-by-reciprocal (valid for 0 <= n < 2**32)."""
    return (n * 0xAAAAAAAB) >> 33


if __name__ == "__main__":
    for x, c in [(7, 10), (13, 255), (5, 0)]:
        v, recipe = mul_const(x, c)
        assert v == x * c
        print(f"{x} * {c} = {v} = {recipe}")
    for a, b in [(12, 34), (999, 0), (123, 456)]:
        assert peasant_mul(a, b) == a * b
    for n, d in [(100, 7), (2**20 + 3, 1000), (5, 9)]:
        assert shift_divmod(n, d) == divmod(n, d)
    assert all(div3(n) == n // 3 for n in list(range(5000)) + [2**32 - 1])
    print("peasant, divmod, div3 all ok")
