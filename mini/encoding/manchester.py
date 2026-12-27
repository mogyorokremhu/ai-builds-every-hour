"""Manchester (IEEE 802.3) line coding: 1 -> low/high, 0 -> high/low, plus differential variant."""


def encode(bits: str) -> str:
    return "".join("01" if b == "1" else "10" for b in bits)


def decode(sig: str) -> str:
    if len(sig) % 2:
        raise ValueError("odd length")
    out = []
    for i in range(0, len(sig), 2):
        pair = sig[i:i + 2]
        if pair not in ("01", "10"):
            raise ValueError(f"no mid-bit transition at {i}")
        out.append("1" if pair == "01" else "0")
    return "".join(out)


def diff_encode(bits: str, level: str = "0") -> str:
    """Differential: 0 = transition at start of bit, 1 = none; always transition mid-bit."""
    out = []
    for b in bits:
        if b == "0":
            level = "1" if level == "0" else "0"
        out.append(level)
        level = "1" if level == "0" else "0"
        out.append(level)
    return "".join(out)


if __name__ == "__main__":
    s = "1011001110"
    assert decode(encode(s)) == s
    print(s, "->", encode(s), "| diff:", diff_encode(s))
    print("ok")
