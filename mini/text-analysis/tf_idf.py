"""TF-IDF: rank the most distinctive words of each document in a small corpus."""
import math
import re
from collections import Counter


def tokens(text: str) -> list[str]:
    return re.findall(r"[a-z']+", text.lower())


def tf_idf(docs: list[str]) -> list[dict[str, float]]:
    """Return a {word: score} dict per document (smoothed idf)."""
    toks = [tokens(d) for d in docs]
    df = Counter(w for t in toks for w in set(t))
    n = len(docs)
    out = []
    for t in toks:
        c = Counter(t)
        out.append({w: (k / len(t)) * (math.log((1 + n) / (1 + df[w])) + 1) for w, k in c.items()})
    return out


if __name__ == "__main__":
    docs = ["the cat sat on the mat", "the dog chased the cat", "stars and planets orbit the sun"]
    for d, s in zip(docs, tf_idf(docs)):
        top = sorted(s, key=lambda w: -s[w])[:3]
        print(d, "->", top)
    assert "the" not in sorted(tf_idf(docs)[2], key=lambda w: -tf_idf(docs)[2][w])[:3]
