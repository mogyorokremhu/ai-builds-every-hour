"""Group words into anagram families."""
import sys
from collections import defaultdict

WORDS = "listen silent enlist tinsel stone notes onset tones apple pale leap plea peal heal".split()


def groups(words: list[str], min_size: int = 2) -> list[list[str]]:
    d: dict[str, list[str]] = defaultdict(list)
    for w in words:
        d["".join(sorted(w.lower()))].append(w)
    return sorted((g for g in d.values() if len(g) >= min_size), key=lambda g: (-len(g), g))


if __name__ == "__main__":
    for g in groups(sys.argv[1:] or WORDS):
        print(len(g), " ".join(g))
