"""Find word collocations by pointwise mutual information (PMI)."""
import math
import re
from collections import Counter


def collocations(text: str, min_count: int = 2):
    """Return (bigram, pmi) pairs for bigrams seen at least min_count times, best first."""
    words = re.findall(r"[a-z']+", text.lower())
    uni = Counter(words)
    bi = Counter(zip(words, words[1:]))
    n, nb = len(words), max(len(words) - 1, 1)
    out = []
    for (a, b), c in bi.items():
        if c >= min_count:
            out.append(((a, b), math.log2((c / nb) / ((uni[a] / n) * (uni[b] / n)))))
    return sorted(out, key=lambda x: -x[1])


if __name__ == "__main__":
    t = "new york is big. i love new york. san francisco is nice. san francisco and new york are cities. the cat and the dog and the bird"
    res = collocations(t)
    assert res and res[0][0] in {("new", "york"), ("san", "francisco")}
    for (a, b), s in res:
        print(f"{a} {b}: {s:.2f}")
