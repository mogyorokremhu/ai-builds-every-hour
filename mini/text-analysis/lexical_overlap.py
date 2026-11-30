"""Compare two texts by vocabulary overlap: Jaccard, Dice and cosine similarity."""
import math
import re
from collections import Counter


def vocab(text: str) -> Counter:
    return Counter(re.findall(r"[a-z']+", text.lower()))


def similarity(a: str, b: str) -> dict:
    va, vb = vocab(a), vocab(b)
    sa, sb = set(va), set(vb)
    inter = len(sa & sb)
    dot = sum(va[w] * vb[w] for w in sa & sb)
    na = math.sqrt(sum(v * v for v in va.values()))
    nb = math.sqrt(sum(v * v for v in vb.values()))
    return {
        "jaccard": inter / len(sa | sb) if sa | sb else 1.0,
        "dice": 2 * inter / (len(sa) + len(sb)) if sa or sb else 1.0,
        "cosine": dot / (na * nb) if na and nb else 0.0,
    }


if __name__ == "__main__":
    s = similarity("the cat sat", "the cat sat")
    assert all(abs(v - 1) < 1e-9 for v in s.values())
    assert similarity("a b", "c d")["jaccard"] == 0
    print(similarity("the quick brown fox", "the lazy brown dog"))
