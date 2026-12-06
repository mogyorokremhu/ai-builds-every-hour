"""Translate all six reading frames of a DNA sequence."""

BASES = "TCAG"
AMINO = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
CODONS = {a + b + c: AMINO[i] for i, (a, b, c) in enumerate(
    (x, y, z) for x in BASES for y in BASES for z in BASES)}


def revcomp(seq: str) -> str:
    return seq.upper().translate(str.maketrans("ACGT", "TGCA"))[::-1]


def translate(seq: str) -> str:
    seq = seq.upper()
    return "".join(CODONS.get(seq[i:i + 3], "X") for i in range(0, len(seq) - 2, 3))


def six_frames(seq: str) -> dict[str, str]:
    out = {}
    for strand, s in (("+", seq), ("-", revcomp(seq))):
        for f in range(3):
            out[f"{strand}{f + 1}"] = translate(s[f:])
    return out


if __name__ == "__main__":
    assert translate("ATGGCCTAA") == "MA*"
    fr = six_frames("ATGGCCTAA")
    assert fr["+1"] == "MA*" and len(fr) == 6
    assert revcomp("ATGC") == "GCAT"
    for k, v in fr.items():
        print(k, v)
    print("six_frames ok")
