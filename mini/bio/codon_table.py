"""Translate RNA/DNA to protein using the standard genetic code."""
from itertools import product

BASES = "TCAG"
AMINO = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
TABLE = {"".join(c): a for c, a in zip(product(BASES, repeat=3), AMINO)}


def translate(dna: str) -> str:
    dna = dna.upper().replace("U", "T")
    out = []
    for i in range(0, len(dna) - 2, 3):
        aa = TABLE[dna[i:i + 3]]
        if aa == "*":
            break
        out.append(aa)
    return "".join(out)


if __name__ == "__main__":
    p = translate("ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG")
    print(p)
    assert p == "MAIVMGR"
    assert len(TABLE) == 64 and list(TABLE.values()).count("*") == 3
    assert translate("AUGUUUUAA") == "MF"
    print("ok")
