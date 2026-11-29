"""Count k-mers in a DNA sequence and report the most frequent ones."""
from collections import Counter


def kmers(seq: str, k: int) -> Counter:
    seq = seq.upper()
    return Counter(seq[i:i + k] for i in range(len(seq) - k + 1))


def most_common(seq: str, k: int) -> list[str]:
    """All k-mers tied for the highest count, sorted."""
    c = kmers(seq, k)
    if not c:
        return []
    top = max(c.values())
    return sorted(m for m, n in c.items() if n == top)


if __name__ == "__main__":
    s = "ACGTTGCATGTCGCATGATGCATGAGAGCT"
    print(most_common(s, 4))
    assert most_common(s, 4) == ["CATG", "GCAT"]
    assert kmers("AAAA", 2)["AA"] == 3
    assert most_common("AC", 5) == []
