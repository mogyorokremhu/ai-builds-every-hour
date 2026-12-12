"""Find homopolymer runs (e.g. AAAAAA) of at least N bases; sequencing-error hotspots."""
from itertools import groupby


def runs(seq: str, min_len: int = 5):
    """Return (start, base, length) for each homopolymer run >= min_len."""
    out, pos = [], 0
    for base, grp in groupby(seq.upper()):
        n = len(list(grp))
        if n >= min_len:
            out.append((pos, base, n))
        pos += n
    return out


if __name__ == "__main__":
    print(runs("ACGTTTTTTGACCCCCCCATAAAAA", 5))
