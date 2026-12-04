"""Complement a complete DFA and check language emptiness. Run: python dfa_complement.py"""
from __future__ import annotations
from collections import deque


def complement(states, alphabet, start, accepting, delta):
    return states, alphabet, start, set(states) - set(accepting), delta


def accepts(m, word):
    states, _, start, acc, delta = m
    s = start
    for ch in word:
        s = delta[(s, ch)]
    return s in acc


def shortest_accepted(m):
    """BFS for the shortest accepted word, or None if the language is empty."""
    states, alphabet, start, acc, delta = m
    seen, q = {start}, deque([(start, "")])
    while q:
        s, w = q.popleft()
        if s in acc:
            return w
        for ch in alphabet:
            n = delta[(s, ch)]
            if n not in seen:
                seen.add(n)
                q.append((n, w + ch))
    return None


if __name__ == "__main__":
    # strings over {a,b} with an even number of a's
    delta = {(0, "a"): 1, (0, "b"): 0, (1, "a"): 0, (1, "b"): 1}
    even = ({0, 1}, "ab", 0, {0}, delta)
    odd = complement(*even)
    print("even shortest:", repr(shortest_accepted(even)))
    print("odd shortest:", repr(shortest_accepted(odd)))
    print("abab even?", accepts(even, "abab"), "odd?", accepts(odd, "abab"))
