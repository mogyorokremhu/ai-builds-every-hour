"""Z85 (ZeroMQ RFC 32) encoder/decoder: a printable base85 with a URL/source-safe alphabet."""
ALPHABET = ("0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
            ".-:+=^!/*?&<>()[]{}@%$#")
INDEX = {c: i for i, c in enumerate(ALPHABET)}


def encode(data: bytes) -> str:
    if len(data) % 4:
        raise ValueError("Z85 input length must be a multiple of 4")
    out = []
    for i in range(0, len(data), 4):
        v = int.from_bytes(data[i:i + 4], "big")
        out.append("".join(ALPHABET[(v // 85 ** p) % 85] for p in range(4, -1, -1)))
    return "".join(out)


def decode(text: str) -> bytes:
    if len(text) % 5:
        raise ValueError("Z85 text length must be a multiple of 5")
    out = bytearray()
    for i in range(0, len(text), 5):
        v = 0
        for ch in text[i:i + 5]:
            v = v * 85 + INDEX[ch]
        out += v.to_bytes(4, "big")
    return bytes(out)


if __name__ == "__main__":
    vec = bytes([0x86, 0x4F, 0xD2, 0x6F, 0xB5, 0x59, 0xF7, 0x5B])
    assert encode(vec) == "HelloWorld"
    assert decode("HelloWorld") == vec
    blob = bytes(range(64))
    assert decode(encode(blob)) == blob
    print(encode(b"abcd"), "ok")
