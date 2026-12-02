"""Word ladder: shortest chain changing one letter at a time (BFS).

Usage: python word_ladder.py cold warm
"""
import sys
from collections import deque

WORDS = set("""cold cord card ward warm worm word wore core core care dare dark dank bank
band bond bold gold gild wild wind wine wire fire fine fins pins pits pots pats cats
cots cogs dogs dots hots hats bats bits sits sets""".split())


def ladder(a: str, b: str, words=WORDS) -> list[str] | None:
    """Return shortest ladder from a to b through words, or None."""
    words = set(words) | {a, b}
    prev = {a: None}
    q = deque([a])
    while q:
        w = q.popleft()
        if w == b:
            path = []
            while w is not None:
                path.append(w)
                w = prev[w]
            return path[::-1]
        for i in range(len(w)):
            for c in "abcdefghijklmnopqrstuvwxyz":
                n = w[:i] + c + w[i + 1:]
                if n in words and n not in prev:
                    prev[n] = w
                    q.append(n)
    return None


if __name__ == "__main__":
    a, b = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("cold", "warm")
    r = ladder(a, b)
    print(" -> ".join(r) if r else "no ladder")
