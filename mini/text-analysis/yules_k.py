"""Yule's K: a vocabulary-richness measure that is mostly independent of text length."""
from collections import Counter
import re


def yules_k(text: str) -> float:
    """K = 10^4 * (sum(i^2 * V_i) - N) / N^2, where V_i = words occurring i times."""
    words = re.findall(r"[a-z']+", text.lower())
    n = len(words)
    if n == 0:
        return 0.0
    spectrum = Counter(Counter(words).values())
    s2 = sum(i * i * v for i, v in spectrum.items())
    return 10_000 * (s2 - n) / (n * n)


if __name__ == "__main__":
    varied = "the quick brown fox jumps over a lazy dog while seven wizards box nearby"
    repeated = "the cat the cat the cat the cat sat on the mat the cat"
    kv, kr = yules_k(varied), yules_k(repeated)
    print(f"varied   K = {kv:.1f}\nrepeated K = {kr:.1f}")
    assert kv == 0.0 and kr > kv
    print("ok")
