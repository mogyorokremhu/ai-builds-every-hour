"""Chinese counting rods: encode integers as rod numerals (vertical/horizontal alternating by place)."""

VERTICAL = ["", "|", "||", "|||", "||||", "|||||", "T", "TT", "TTT", "TTTT"]
HORIZONTAL = ["", "-", "=", "≡", "≣", "≣-", "⊥", "⊥⊥", "⊥⊥⊥", "⊥⊥⊥⊥"]


def encode(n: int) -> list[str]:
    """Rod symbols per place, most significant first; units are vertical, tens horizontal, and so on."""
    if n < 0:
        raise ValueError("n must be non-negative")
    digits = [int(c) for c in str(n)][::-1]
    out = []
    for place, d in enumerate(digits):
        table = VERTICAL if place % 2 == 0 else HORIZONTAL
        out.append(table[d] if d else "0")  # a blank place is written as a gap; shown as 0
    return out[::-1]


def decode(digits: list[int]) -> int:
    return int("".join(map(str, digits)))


if __name__ == "__main__":
    for n in (7, 38, 406, 1999):
        print(n, " ".join(encode(n)))
