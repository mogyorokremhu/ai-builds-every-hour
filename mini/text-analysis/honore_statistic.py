"""Honore's statistic R: lexical richness from vocabulary size and hapax count."""
import math
import re
from collections import Counter


def honore_r(text: str) -> float:
    """R = 100 * ln(N) / (1 - V1/V); infinite when every word is a hapax."""
    words = re.findall(r"[a-z']+", text.lower())
    if not words:
        return 0.0
    counts = Counter(words)
    v, v1, n = len(counts), sum(1 for c in counts.values() if c == 1), len(words)
    if v1 == v:
        return math.inf
    return 100 * math.log(n) / (1 - v1 / v)


if __name__ == "__main__":
    text = "to be or not to be that is the question to be is to do"
    r = honore_r(text)
    print(f"R = {r:.1f}")
    assert math.isinf(honore_r("every single word here differs"))
    assert r > 0
    print("ok")
