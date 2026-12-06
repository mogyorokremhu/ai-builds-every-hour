"""Reverse complement of DNA/RNA, with IUPAC ambiguity codes."""
import sys

COMP = dict(zip("ACGTRYSWKMBDHVN", "TGCAYRSWMKVHDBN"))


def reverse_complement(seq: str, rna: bool = False) -> str:
    out = "".join(COMP[c] for c in reversed(seq.upper().replace("U", "T")))
    return out.replace("T", "U") if rna else out


if __name__ == "__main__":
    s = sys.argv[1] if len(sys.argv) > 1 else "ATGCGTNRY"
    print(s, "->", reverse_complement(s))
    assert reverse_complement("AAGC") == "GCTT"
    assert reverse_complement(reverse_complement(s)) == s.upper()
