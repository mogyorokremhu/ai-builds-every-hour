"""Palindrome toolkit: check phrases, longest palindromic substring, and make palindromes."""
from __future__ import annotations


def normalize(s: str) -> str:
    """Lowercase letters and digits only."""
    return "".join(c for c in s.lower() if c.isalnum())


def is_palindrome(s: str) -> bool:
    n = normalize(s)
    return n == n[::-1]


def longest_palindromic_substring(s: str) -> str:
    """Expand-around-center, O(n^2)."""
    best = ""
    for i in range(len(s)):
        for lo, hi in ((i, i), (i, i + 1)):
            while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
                lo, hi = lo - 1, hi + 1
            if hi - lo - 1 > len(best):
                best = s[lo + 1:hi]
    return best


def shortest_palindrome_prefix_add(s: str) -> str:
    """Shortest palindrome by prepending characters."""
    for k in range(len(s), -1, -1):
        if s[:k] == s[:k][::-1]:
            return s[k:][::-1] + s
    return s


if __name__ == "__main__":
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("hello")
    assert longest_palindromic_substring("babad") in ("bab", "aba")
    assert shortest_palindrome_prefix_add("aacecaaa") == "aaacecaaa"
    assert shortest_palindrome_prefix_add("abcd") == "dcbabcd"
    print("ok")
