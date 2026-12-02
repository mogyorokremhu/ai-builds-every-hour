"""Spelling Bee helper: find words using 7 letters, each at least 4 long, containing the center letter."""
from __future__ import annotations

WORDS = """bake cake cable bleak blank black lake leak lack back beak bacon bean clean clan
canal cabal ablaze balance blanket cable calla lane lace knack kebab kale ankle
alack banal bleach beach cheek check cheap peach reach teach beacon backlane""".split()


def is_valid(word: str, letters: str, center: str) -> bool:
    """A word is valid if len>=4, uses only `letters`, and contains `center`."""
    return len(word) >= 4 and center in word and set(word) <= set(letters)


def is_pangram(word: str, letters: str) -> bool:
    """True if the word uses all seven letters."""
    return set(letters) <= set(word)


def score(word: str, letters: str) -> int:
    """1 point for 4 letters, else length; pangrams get +7."""
    pts = 1 if len(word) == 4 else len(word)
    return pts + (7 if is_pangram(word, letters) else 0)


def solve(letters: str, center: str, words=WORDS) -> list[tuple[str, int]]:
    """Return (word, score) pairs, best first."""
    found = {w for w in words if is_valid(w, letters, center)}
    return sorted(((w, score(w, letters)) for w in found), key=lambda t: (-t[1], t[0]))


if __name__ == "__main__":
    res = solve("abcklen", "a")
    for w, s in res:
        print(f"{w:10} {s}")
    assert ("bake", 1) in res and ("clean", 5) in res
    assert not is_valid("beach", "abcklen", "a")
    print("ok")
