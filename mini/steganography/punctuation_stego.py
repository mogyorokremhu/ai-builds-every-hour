"""Hide bits in the choice of sentence terminators: '.' = 0, '!' = 1.

Usage: python punctuation_stego.py   (runs a demo)
"""
import re


def encode(sentences: list[str], bits: str) -> str:
    if len(bits) > len(sentences):
        raise ValueError("not enough sentences")
    out = []
    for i, s in enumerate(sentences):
        mark = "!" if i < len(bits) and bits[i] == "1" else "."
        out.append(s.rstrip(".!") + mark)
    return " ".join(out)


def decode(text: str) -> str:
    return "".join("1" if m == "!" else "0" for m in re.findall(r"[.!]", text))


if __name__ == "__main__":
    t = encode(["It rained", "We stayed in", "Tea was made", "Books were read", "Night came"], "10110")
    print(t)
    print(decode(t))
