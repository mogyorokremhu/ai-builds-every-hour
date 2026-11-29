"""Bech32 (BIP-173) checksum, encode and decode for 5-bit data groups."""
CHARSET = "qpzry9x8gf2tvdw0s3jn54khce6mua7l"
GEN = [0x3B6A57B2, 0x26508E6D, 0x1EA119FA, 0x3D4233DD, 0x2A1462B3]


def polymod(values):
    chk = 1
    for v in values:
        top = chk >> 25
        chk = (chk & 0x1FFFFFF) << 5 ^ v
        for i in range(5):
            if (top >> i) & 1:
                chk ^= GEN[i]
    return chk


def hrp_expand(hrp):
    return [ord(c) >> 5 for c in hrp] + [0] + [ord(c) & 31 for c in hrp]


def encode(hrp: str, data: list) -> str:
    pm = polymod(hrp_expand(hrp) + data + [0] * 6) ^ 1
    check = [(pm >> 5 * (5 - i)) & 31 for i in range(6)]
    return hrp + "1" + "".join(CHARSET[d] for d in data + check)


def decode(text: str):
    hrp, _, rest = text.lower().rpartition("1")
    data = [CHARSET.index(c) for c in rest]
    if polymod(hrp_expand(hrp) + data) != 1:
        raise ValueError("bad checksum")
    return hrp, data[:-6]


if __name__ == "__main__":
    s = encode("test", [1, 2, 3, 4, 5, 31, 0])
    print(s)
    assert decode(s) == ("test", [1, 2, 3, 4, 5, 31, 0])
    assert decode("A12UEL5L")[0] == "a"  # BIP-173 valid empty-data vector
