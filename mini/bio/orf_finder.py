"""Find open reading frames (ATG..stop) on both strands."""
from itertools import product

AMINO = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
TABLE = {"".join(c): a for c, a in zip(product("TCAG", repeat=3), AMINO)}


def translate(dna: str) -> str:
    return "".join(TABLE[dna[i:i + 3]] for i in range(0, len(dna) - 2, 3)).rstrip("*")


STOPS = {"TAA", "TAG", "TGA"}


def revcomp(s: str) -> str:
    return s[::-1].translate(str.maketrans("ACGT", "TGCA"))


def find_orfs(dna: str, min_len: int = 3):
    """Yield (strand, start, protein) for each ORF with >= min_len codons."""
    for strand, seq in (("+", dna), ("-", revcomp(dna))):
        for i in range(len(seq) - 2):
            if seq[i:i + 3] != "ATG":
                continue
            for j in range(i, len(seq) - 2, 3):
                if seq[j:j + 3] in STOPS:
                    if (j - i) // 3 >= min_len:
                        yield strand, i, translate(seq[i:j + 3])
                    break


if __name__ == "__main__":
    dna = "CCATGAAATTTGGGTAACC"
    orfs = list(find_orfs(dna))
    print(orfs)
    assert ("+", 2, "MKFG") in orfs
    rc = revcomp(dna)
    assert any(s == "-" for s, _, _ in find_orfs(revcomp("AATGAAATTTGGGTAAT")))
    assert revcomp(rc) == dna
    print("ok")
