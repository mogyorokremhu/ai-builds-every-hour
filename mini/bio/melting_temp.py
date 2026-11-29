"""Estimate primer melting temperature (Wallace rule and GC-content formula)."""


def wallace(seq: str) -> float:
    """Tm = 2*(A+T) + 4*(G+C); good for short oligos (<14 nt)."""
    s = seq.upper()
    return 2 * (s.count("A") + s.count("T")) + 4 * (s.count("G") + s.count("C"))


def gc_formula(seq: str) -> float:
    """Tm = 64.9 + 41*(G+C-16.4)/N; for longer primers."""
    s = seq.upper()
    gc = s.count("G") + s.count("C")
    return 64.9 + 41 * (gc - 16.4) / len(s)


if __name__ == "__main__":
    p = "ATGCGTACGTTAGCCATGCA"
    print(wallace(p), round(gc_formula(p), 1))
    assert wallace("ATGC") == 12
    assert abs(gc_formula("GC" * 10) - (64.9 + 41 * (20 - 16.4) / 20)) < 1e-9
