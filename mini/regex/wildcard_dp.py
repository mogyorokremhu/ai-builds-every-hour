"""Wildcard matching ('?' one char, '*' any run) by dynamic programming, with a brute-force cross-check."""
from itertools import product


def wildcard(p: str, s: str) -> bool:
    prev = [True] + [False] * len(s)
    for pc in p:
        cur = [prev[0] and pc == "*"] + [False] * len(s)
        for j in range(1, len(s) + 1):
            if pc == "*":
                cur[j] = prev[j] or cur[j - 1]
            else:
                cur[j] = prev[j - 1] and (pc == "?" or pc == s[j - 1])
        prev = cur
    return prev[-1]


def _brute(p, s):
    if not p: return not s
    if p[0] == "*": return any(_brute(p[1:], s[i:]) for i in range(len(s) + 1))
    return bool(s) and (p[0] in ("?", s[0])) and _brute(p[1:], s[1:])


if __name__ == "__main__":
    for lp in range(5):
        for p in map("".join, product("ab?*", repeat=lp)):
            for ls in range(5):
                for s in map("".join, product("ab", repeat=ls)):
                    assert wildcard(p, s) == _brute(p, s), (p, s)
    print("ok")
