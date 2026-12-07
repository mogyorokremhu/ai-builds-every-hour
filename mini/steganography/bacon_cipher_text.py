"""Bacon steganography: encode bits as upper/lower case letters in a cover text."""

ALPHA = "abcdefghiklmnopqrstuwxyz"  # 24-letter Bacon alphabet (i=j, u=v)


def _code(ch: str) -> str:
    ch = {"j": "i", "v": "u"}.get(ch, ch)
    return format(ALPHA.index(ch), "05b")


def embed(secret: str, cover: str) -> str:
    bits = "".join(_code(c) for c in secret.lower() if c.isalpha())
    letters = sum(c.isalpha() for c in cover)
    if len(bits) > letters:
        raise ValueError("cover too short")
    out, i = [], 0
    for c in cover:
        if c.isalpha() and i < len(bits):
            out.append(c.upper() if bits[i] == "1" else c.lower())
            i += 1
        else:
            out.append(c.lower() if c.isalpha() else c)
    return "".join(out)


def extract(stego: str) -> str:
    bits = "".join("1" if c.isupper() else "0" for c in stego if c.isalpha())
    # only whole 5-bit groups; trailing lowercase padding decodes to 'a', so strip by length hint
    return "".join(ALPHA[int(bits[i:i + 5], 2)] for i in range(0, len(bits) - 4, 5) if int(bits[i:i + 5], 2) < 24)


if __name__ == "__main__":
    cover = "the quick brown fox jumps over the lazy dog and keeps running far away"
    s = embed("hello", cover)
    print(s)
    assert extract(s).startswith("hello")
    print("ok")
