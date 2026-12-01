"""Find anagrams and sub-anagrams of a word using sorted-letter signatures."""
from __future__ import annotations
from collections import Counter, defaultdict

WORDS = """listen silent enlist tinsel inlets stone notes onset tones steno least slate stale
steal tales teals tesla later alert alter artel rates stare aster taser tears pots stop tops
spot post opts apes peas spae pase evil vile live veil levi dear dare read reda rated trade
tread cared cedar arced raced race care acre""".split()


def signature(word: str) -> str:
    return "".join(sorted(word.lower()))


def group_anagrams(words: list[str]) -> list[list[str]]:
    groups: dict[str, list[str]] = defaultdict(list)
    for w in words:
        groups[signature(w)].append(w)
    return sorted((sorted(g) for g in groups.values() if len(g) > 1), key=lambda g: (-len(g), g))


def sub_anagrams(letters: str, words: list[str], min_len: int = 3) -> list[str]:
    """Words that can be spelled using a subset of `letters`."""
    pool = Counter(letters.lower())
    out = [w for w in set(words) if len(w) >= min_len and not (Counter(w) - pool)]
    return sorted(out, key=lambda w: (-len(w), w))


def main() -> None:
    for g in group_anagrams(WORDS):
        print(" ".join(g))
    print("from 'staler':", sub_anagrams("staler", WORDS))
    assert ["alert", "alter", "artel", "later"] == next(g for g in group_anagrams(WORDS) if "later" in g)
    assert "stale" in sub_anagrams("staler", WORDS)
    print("ok")


if __name__ == "__main__":
    main()
