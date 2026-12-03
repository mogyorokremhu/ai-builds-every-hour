"""Base36 integer/bytes codec, checked against int(..., 36)."""
import os

DIGITS = "0123456789abcdefghijklmnopqrstuvwxyz"


def encode_int(n: int) -> str:
    if n < 0:
        return "-" + encode_int(-n)
    if n == 0:
        return "0"
    out = []
    while n:
        n, r = divmod(n, 36)
        out.append(DIGITS[r])
    return "".join(reversed(out))


def decode_int(s: str) -> int:
    neg = s.startswith("-")
    n = 0
    for c in s.lstrip("-").lower():
        n = n * 36 + DIGITS.index(c)
    return -n if neg else n


def encode_bytes(data: bytes) -> str:
    """Encode bytes, preserving leading zero bytes as leading '0' chars."""
    lead = len(data) - len(data.lstrip(b"\0"))
    return "0" * lead + (encode_int(int.from_bytes(data, "big")) if data[lead:] else "")


def decode_bytes(s: str) -> bytes:
    lead = len(s) - len(s.lstrip("0"))
    rest = s[lead:]
    n = decode_int(rest) if rest else 0
    body = n.to_bytes((n.bit_length() + 7) // 8, "big") if n else b""
    return b"\0" * lead + body


if __name__ == "__main__":
    for n in (0, 1, 35, 36, 123456789, -999, 2**100):
        assert decode_int(encode_int(n)) == n
        if n >= 0:
            assert encode_int(n) == (DIGITS[n] if n < 36 else encode_int(n))
            assert int(encode_int(n), 36) == n
    for _ in range(200):
        d = os.urandom(12)
        assert decode_bytes(encode_bytes(d)) == d
    assert decode_bytes(encode_bytes(b"\0\0hi")) == b"\0\0hi"
    print("base36 ok:", encode_int(123456789), encode_bytes(b"hello"))
