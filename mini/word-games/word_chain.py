"""Longest word chain where each word starts with the last letter of the previous one."""
from __future__ import annotations
from functools import lru_cache

WORDS = """apple eagle elephant tiger rabbit tree emu umbrella apricot tomato otter
rhino octopus snake eel lemon nest tulip pear rose egg goat""".split()


def longest_chain(words: list[str]) -> list[str]:
    words = sorted(set(words))

    def best_from(word: str, used: frozenset[str]) -> list[str]:
        best: list[str] = []
        for w in words:
            if w not in used and w[0] == word[-1]:
                cand = best_from(w, used | {w})
                if len(cand) > len(best):
                    best = cand
        return [word] + best

    best: list[str] = []
    for w in words:
        c = best_from(w, frozenset({w}))
        if len(c) > len(best):
            best = c
    return best


def is_valid_chain(chain: list[str]) -> bool:
    return len(set(chain)) == len(chain) and all(a[-1] == b[0] for a, b in zip(chain, chain[1:]))


if __name__ == "__main__":
    small = WORDS[:12]
    chain = longest_chain(small)
    print(" -> ".join(chain))
    assert is_valid_chain(chain) and len(chain) >= 5
    assert longest_chain(["ab", "cd"]) in (["ab"], ["cd"])
    print("ok")
