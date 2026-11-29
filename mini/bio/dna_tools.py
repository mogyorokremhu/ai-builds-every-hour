"""DNA basics: complement, reverse complement, GC content, transcription."""

COMP = {"A": "T", "T": "A", "G": "C", "C": "G"}


def complement(s: str) -> str:
    return "".join(COMP[c] for c in s)


def reverse_complement(s: str) -> str:
    return complement(s)[::-1]


def gc_content(s: str) -> float:
    return (s.count("G") + s.count("C")) / len(s) if s else 0.0


def transcribe(s: str) -> str:
    return s.replace("T", "U")


if __name__ == "__main__":
    seq = "ATGCGTACCTTAGGC"
    print(seq, "->", reverse_complement(seq), f"GC={gc_content(seq):.2%}", transcribe(seq))
    assert reverse_complement("AAGC") == "GCTT"
    assert gc_content("GGCC") == 1.0
    assert reverse_complement(reverse_complement(seq)) == seq
    print("ok")
