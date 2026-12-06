"""Simulate a restriction digest: find cut sites and fragment lengths."""

ENZYMES = {  # name: (recognition site, cut offset from site start on top strand)
    "EcoRI": ("GAATTC", 1),
    "BamHI": ("GGATCC", 1),
    "HindIII": ("AAGCTT", 1),
    "SmaI": ("CCCGGG", 3),
    "NotI": ("GCGGCCGC", 2),
}


def cut_positions(seq: str, enzyme: str) -> list[int]:
    """Indices in seq (top strand) where the enzyme cuts."""
    site, off = ENZYMES[enzyme]
    seq = seq.upper()
    out, i = [], seq.find(site)
    while i != -1:
        out.append(i + off)
        i = seq.find(site, i + 1)
    return out


def digest(seq: str, *enzymes: str) -> list[int]:
    """Fragment lengths of a linear molecule cut by the given enzymes."""
    cuts = sorted({p for e in enzymes for p in cut_positions(seq, e)})
    edges = [0] + cuts + [len(seq)]
    return [b - a for a, b in zip(edges, edges[1:]) if b > a]


if __name__ == "__main__":
    s = "AAGAATTCCCGGATCCTTGAATTCAA"
    assert cut_positions(s, "EcoRI") == [3, 19]
    assert digest(s, "EcoRI") == [3, 16, 7]
    assert sum(digest(s, "EcoRI", "BamHI")) == len(s)
    assert digest("ACGT", "EcoRI") == [4]
    print("restriction_digest ok")
