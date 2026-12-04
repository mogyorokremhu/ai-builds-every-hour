"""Score words by letter rarity (English frequency) and rank a word list."""
from __future__ import annotations

FREQ = dict(zip("etaoinshrdlcumwfgypbvkjxqz", range(26)))


def rarity(word: str) -> int:
    """Higher = rarer letters. Sum of frequency ranks of distinct letters."""
    return sum(FREQ[c] for c in set(word.lower()) if c in FREQ)


def rank(words: list[str]) -> list[tuple[str, int]]:
    return sorted(((w, rarity(w)) for w in words), key=lambda t: (-t[1], t[0]))


if __name__ == "__main__":
    ws = ["tea", "jazz", "quiz", "rate", "xylem", "stone"]
    for w, s in rank(ws):
        print(f"{w:8}{s}")
    assert rank(ws)[0][0] == "xylem" or rank(ws)[0][0] == "quiz"
    assert rarity("aaa") == rarity("a") == 2
    print("ok")
