"""Hide bits in the gaps between words: one space = 0, two spaces = 1.

Usage: python double_space_stego.py   (runs a demo)
"""


def encode(cover: str, bits: str) -> str:
    words = cover.split()
    if len(bits) > len(words) - 1:
        raise ValueError("cover too short")
    out = words[0]
    for i, w in enumerate(words[1:]):
        out += ("  " if i < len(bits) and bits[i] == "1" else " ") + w
    return out


def decode(text: str) -> str:
    bits, i = [], 0
    while i < len(text):
        if text[i] == " ":
            j = i
            while j < len(text) and text[j] == " ":
                j += 1
            bits.append("1" if j - i >= 2 else "0")
            i = j
        else:
            i += 1
    return "".join(bits)


if __name__ == "__main__":
    s = encode("a quiet little cover text for hiding bits", "101101")
    print(repr(s))
    print(decode(s)[:6])
