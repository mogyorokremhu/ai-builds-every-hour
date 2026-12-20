"""Carry-less (GF(2)) multiplication and CRC-style polynomial remainder with plain ints."""


def clmul(a: int, b: int) -> int:
    """Multiply polynomials over GF(2): shifts are XORed instead of added."""
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def poly_mod(x: int, p: int) -> int:
    """Remainder of x divided by polynomial p over GF(2)."""
    dp = p.bit_length()
    while x.bit_length() >= dp:
        x ^= p << (x.bit_length() - dp)
    return x


def crc(data: bytes, poly: int = 0x107, width: int = 8) -> int:
    """Bitwise CRC (init 0, no reflection) via polynomial division."""
    x = 0
    for byte in data:
        x = poly_mod((x << 8) | byte, poly) if width == 8 else x
    return poly_mod(x << width, poly)


if __name__ == "__main__":
    assert clmul(0b11, 0b11) == 0b101  # (x+1)^2 = x^2+1
    assert clmul(7, 5) == clmul(5, 7)
    assert poly_mod(clmul(0x57, 0x83), 0x11B) == 0xC1  # AES field example
    print("clmul(0b1011, 0b110) =", bin(clmul(0b1011, 0b110)))
    print("crc8(b'123456789') =", hex(crc(b"123456789")))
