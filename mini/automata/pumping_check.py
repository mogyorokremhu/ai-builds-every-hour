"""Brute-force pumping lemma check: find a split xyz of |y|>0, |xy|<=p so that x y^i z stays in L.
Run: python pumping_check.py"""
from __future__ import annotations


def pumpable(word: str, p: int, in_lang, max_i: int = 4) -> tuple[str, str, str] | None:
    for end in range(1, min(p, len(word)) + 1):
        for start in range(end):
            x, y, z = word[:start], word[start:end], word[end:]
            if all(in_lang(x + y * i + z) for i in range(max_i + 1)):
                return x, y, z
    return None


def even_a(w: str) -> bool:
    return w.count("a") % 2 == 0


def an_bn(w: str) -> bool:
    n = len(w) // 2
    return w == "a" * n + "b" * n


if __name__ == "__main__":
    print("even a's, word 'aab':", pumpable("aab", 3, even_a))
    p = 4
    print("a^n b^n, word 'aaaabbbb':", pumpable("a" * p + "b" * p, p, an_bn))
