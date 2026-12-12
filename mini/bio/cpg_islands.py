"""Find CpG islands: windows >= 200 bp with GC > 50% and observed/expected CpG > 0.6."""


def cpg_stats(w: str):
    w = w.upper()
    c, g = w.count("C"), w.count("G")
    gc = (c + g) / len(w)
    obs_exp = w.count("CG") * len(w) / (c * g) if c and g else 0.0
    return gc, obs_exp


def find_islands(seq: str, size: int = 200, step: int = 10):
    """Return merged (start, end) intervals of qualifying windows."""
    hits = []
    for i in range(0, len(seq) - size + 1, step):
        gc, oe = cpg_stats(seq[i:i + size])
        if gc > 0.5 and oe > 0.6:
            hits.append((i, i + size))
    merged = []
    for s, e in hits:
        if merged and s <= merged[-1][1]:
            merged[-1] = (merged[-1][0], e)
        else:
            merged.append((s, e))
    return merged


if __name__ == "__main__":
    import random
    random.seed(3)
    flank = "".join(random.choice("AT") for _ in range(300))
    island = "CG" * 150 + "GCGC" * 20
    print(find_islands(flank + island + flank))
