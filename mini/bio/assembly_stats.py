"""Assembly statistics: N50, L50, mean and total length from contig lengths."""


def n50(lengths: list[int], frac: float = 0.5) -> tuple[int, int]:
    """Return (N50, L50): the contig length and count covering `frac` of the total."""
    ls = sorted(lengths, reverse=True)
    total, run = sum(ls), 0
    for i, x in enumerate(ls, 1):
        run += x
        if run >= total * frac:
            return x, i
    return 0, 0


def summary(lengths: list[int]) -> dict:
    n, l = n50(lengths)
    return {"contigs": len(lengths), "total": sum(lengths),
            "mean": sum(lengths) / len(lengths) if lengths else 0.0,
            "longest": max(lengths, default=0), "N50": n, "L50": l}


if __name__ == "__main__":
    assert n50([2, 2, 2, 3, 3, 4, 8, 8]) == (8, 2)
    assert n50([10]) == (10, 1)
    assert summary([5, 5])["mean"] == 5.0
    print(summary([2, 2, 2, 3, 3, 4, 8, 8]))
    print("assembly_stats ok")
