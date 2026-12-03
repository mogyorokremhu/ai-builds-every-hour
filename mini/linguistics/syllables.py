"""Rough English syllable counter using vowel-group heuristics."""
import re
import sys


def count_syllables(word: str) -> int:
    """Estimate syllables in a word."""
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    groups = re.findall(r"[aeiouy]+", w)
    n = len(groups)
    if w.endswith("e") and not w.endswith(("le", "ee")) and n > 1:
        n -= 1
    return max(n, 1)


if __name__ == "__main__":
    for word in sys.argv[1:] or ["hello", "syllable", "table", "queue", "rhythm"]:
        print(f"{word}: {count_syllables(word)}")
