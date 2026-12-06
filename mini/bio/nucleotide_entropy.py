"""Shannon entropy of a sequence, whole and in sliding windows (low = repetitive)."""
import math
from collections import Counter


def entropy(seq: str) -> float:
    n = len(seq)
    if n == 0:
        return 0.0
    return -sum(c / n * math.log2(c / n) for c in Counter(seq.upper()).values())


def window_entropy(seq: str, size: int = 8):
    return [round(entropy(seq[i:i + size]), 3) for i in range(len(seq) - size + 1)]


if __name__ == "__main__":
    s = "AAAAAAAAACGTACGTTGCAAGCTTAGC"
    print("total", round(entropy(s), 3))
    print(window_entropy(s))
    assert entropy("AAAA") == 0.0
    assert abs(entropy("ACGT") - 2.0) < 1e-9
