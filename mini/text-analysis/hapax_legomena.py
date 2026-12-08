"""Hapax legomena: words that occur exactly once, and what share of the vocabulary they are."""
import re
from collections import Counter


def hapax(text: str) -> tuple[list[str], float]:
    c = Counter(re.findall(r"[a-z']+", text.lower()))
    h = sorted(w for w, k in c.items() if k == 1)
    return h, len(h) / len(c) if c else 0.0


if __name__ == "__main__":
    words, share = hapax("to be or not to be that is the question whether tis nobler")
    print(f"{len(words)} hapax, {share:.0%} of vocabulary:", ", ".join(words))
    assert "to" not in words and "question" in words
