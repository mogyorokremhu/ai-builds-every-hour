"""Cryptogram helper: frequency analysis, pattern signatures, and substitution cipher apply."""
from __future__ import annotations

from collections import Counter

ENGLISH_ORDER = "etaoinshrdlcumwfgypbvkjxqz"


def pattern(word: str) -> str:
    """Letter-repeat signature: 'hello' -> 'abccd'."""
    seen: dict[str, str] = {}
    return "".join(seen.setdefault(c, chr(97 + len(seen))) for c in word.lower())


def frequency_guess(cipher: str) -> dict[str, str]:
    """Map cipher letters to plaintext letters by frequency rank."""
    counts = Counter(c for c in cipher.lower() if c.isalpha())
    ranked = [c for c, _ in counts.most_common()]
    return {c: ENGLISH_ORDER[i] for i, c in enumerate(ranked) if i < 26}


def apply(cipher: str, mapping: dict[str, str]) -> str:
    """Apply a substitution mapping; unknown letters show as '_'."""
    return "".join(
        (mapping.get(c.lower(), "_") if c.isalpha() else c) for c in cipher
    )


def encrypt(text: str, key: str) -> str:
    """Encrypt with a 26-letter substitution key."""
    table = {chr(97 + i): k for i, k in enumerate(key)}
    return "".join(table.get(c, c) for c in text.lower())


if __name__ == "__main__":
    assert pattern("hello") == "abccd" and pattern("mississippi") == "abccbccbddb"
    key = "qwertyuiopasdfghjklzxcvbnm"
    ct = encrypt("the quick brown fox", key)
    print(ct)
    inv = {k: chr(97 + i) for i, k in enumerate(key)}
    assert apply(ct, inv) == "the quick brown fox"
    print(apply(ct, frequency_guess(ct)))
    print("ok")
