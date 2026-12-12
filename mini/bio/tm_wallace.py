"""Wallace-rule melting temperature for short primers: Tm = 2*(A+T) + 4*(G+C)."""


def wallace_tm(primer: str) -> int:
    p = primer.upper()
    return 2 * (p.count("A") + p.count("T")) + 4 * (p.count("G") + p.count("C"))


def pair_tm_gap(a: str, b: str) -> int:
    """Absolute Tm difference between two primers (ideal pairs differ by <= 5)."""
    return abs(wallace_tm(a) - wallace_tm(b))


if __name__ == "__main__":
    for s in ("ATGCATGCAT", "GGCCGGCCGG", "ATATATATAT"):
        print(s, wallace_tm(s))
    print("gap", pair_tm_gap("ATGCATGCAT", "GGCCGGCCGG"))
