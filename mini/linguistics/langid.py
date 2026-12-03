"""Tiny language identifier based on letter-frequency distance."""
import sys
from collections import Counter

PROFILES = {
    "english": "etaoinshrdlucmfwypvbg",
    "german": "enisratdhulcgmobwfkzv",
    "french": "esaitnrulodcpmvqfbghj",
    "spanish": "eaosrnidlctumpbhqyvg",
    "hungarian": "eatlsnkomzrigdvbyjhpf",
}


def rank_profile(text: str, size: int = 21) -> str:
    counts = Counter(c for c in text.lower() if c.isalpha())
    return "".join(c for c, _ in counts.most_common(size))


def distance(a: str, b: str) -> int:
    """Out-of-place rank distance between two letter orderings."""
    return sum(abs(i - b.index(c)) if c in b else len(b) for i, c in enumerate(a))


def guess(text: str) -> str:
    prof = rank_profile(text)
    return min(PROFILES, key=lambda k: distance(prof, PROFILES[k]))


if __name__ == "__main__":
    sample = " ".join(sys.argv[1:]) or "the quick brown fox jumps over the lazy dog and then rests in the shade"
    print(guess(sample))
