"""Base58 (Bitcoin alphabet) encoder/decoder with leading-zero handling."""
ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"


def encode(data: bytes) -> str:
    n = int.from_bytes(data, "big")
    out = ""
    while n:
        n, r = divmod(n, 58)
        out = ALPHABET[r] + out
    pad = len(data) - len(data.lstrip(b"\0"))
    return "1" * pad + out


def decode(text: str) -> bytes:
    n = 0
    for c in text:
        n = n * 58 + ALPHABET.index(c)
    body = n.to_bytes((n.bit_length() + 7) // 8, "big")
    pad = len(text) - len(text.lstrip("1"))
    return b"\0" * pad + body


if __name__ == "__main__":
    assert encode(b"hello world") == "StV1DL6CwTryKyV"
    for d in (b"", b"\0", b"\0\0abc", bytes(range(40))):
        assert decode(encode(d)) == d
    print(encode(b"hello world"))
