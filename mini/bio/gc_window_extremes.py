"""Find the GC-richest and GC-poorest windows of a sequence."""


def gc_fraction(s: str) -> float:
    s = s.upper()
    return (s.count("G") + s.count("C")) / len(s) if s else 0.0


def extremes(seq: str, w: int) -> dict:
    """Return the first richest and first poorest window as (start, fraction)."""
    if w <= 0 or w > len(seq):
        raise ValueError("bad window")
    vals = [(i, gc_fraction(seq[i:i + w])) for i in range(len(seq) - w + 1)]
    hi = max(vals, key=lambda t: t[1])
    lo = min(vals, key=lambda t: t[1])
    return {"richest": hi, "poorest": lo}


if __name__ == "__main__":
    r = extremes("AATTGCGCGCAATT", 4)
    assert r["richest"] == (4, 1.0) and r["poorest"] == (0, 0.0)
    assert gc_fraction("") == 0.0
    print(r)
