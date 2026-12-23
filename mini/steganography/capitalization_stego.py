"""Hide bits in letter case: a lowercase letter = 0, uppercase = 1 (letters only).

Usage: python capitalization_stego.py   (runs a demo)
"""


def encode(cover: str, secret: str) -> str:
    bits = "".join(f"{b:08b}" for b in secret.encode())
    letters = sum(c.isalpha() for c in cover)
    if len(bits) > letters:
        raise ValueError(f"cover has {letters} letters, need {len(bits)}")
    out, i = [], 0
    for c in cover:
        if c.isalpha() and i < len(bits):
            out.append(c.upper() if bits[i] == "1" else c.lower())
            i += 1
        else:
            out.append(c)
    return "".join(out)


def decode(stego: str) -> str:
    bits = "".join("1" if c.isupper() else "0" for c in stego if c.isalpha())
    data = bytes(int(bits[i:i + 8], 2) for i in range(0, len(bits) - 7, 8))
    return data.split(b"\x00")[0].decode(errors="replace")


if __name__ == "__main__":
    cover = "the quick brown fox jumps over the lazy dog while the sun sets slowly behind the distant hills"
    s = encode(cover, "hi")
    print(s)
    print(decode(s)[:2])
