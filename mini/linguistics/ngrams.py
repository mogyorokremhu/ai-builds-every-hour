"""Character and word n-gram counts for a text."""
from collections import Counter


def char_ngrams(text: str, n: int) -> Counter:
    t = "".join(c for c in text.lower() if c.isalpha() or c == " ")
    return Counter(t[i:i + n] for i in range(len(t) - n + 1))


def word_ngrams(text: str, n: int) -> Counter:
    w = text.lower().split()
    return Counter(" ".join(w[i:i + n]) for i in range(len(w) - n + 1))


if __name__ == "__main__":
    s = "the quick brown fox jumps over the lazy dog and the quick cat"
    print(char_ngrams(s, 2).most_common(5))
    print(word_ngrams(s, 2).most_common(3))
