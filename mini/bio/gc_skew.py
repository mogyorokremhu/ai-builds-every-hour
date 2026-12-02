"""GC skew (G-C)/(G+C) over sliding windows; cumulative skew minimum hints at origin of replication."""


def gc_skew(seq: str) -> float:
    seq = seq.upper()
    g, c = seq.count("G"), seq.count("C")
    return 0.0 if g + c == 0 else (g - c) / (g + c)


def windows(seq: str, size: int, step: int = 1):
    """Yield (start, skew) for each window."""
    for i in range(0, len(seq) - size + 1, step):
        yield i, gc_skew(seq[i:i + size])


def cumulative_min(seq: str) -> int:
    """Index after which cumulative (G-C) is lowest (first occurrence)."""
    best, best_i, tot = 0, 0, 0
    for i, ch in enumerate(seq.upper(), 1):
        tot += (ch == "G") - (ch == "C")
        if tot < best:
            best, best_i = tot, i
    return best_i


if __name__ == "__main__":
    assert gc_skew("GGGC") == 0.5 and gc_skew("ATAT") == 0.0
    assert [round(s, 2) for _, s in windows("GGCC", 2)] == [1.0, 0.0, -1.0]
    assert cumulative_min("GGCCCCGG") == 6
    print("gc_skew ok")
