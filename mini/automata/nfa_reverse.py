"""Reverse an NFA (flip edges, swap start/accept) and check words against the reversed language."""

NFA = {  # words ending in "ab"
    "start": 0, "accept": {2},
    "edges": {(0, "a"): {0, 1}, (0, "b"): {0}, (1, "b"): {2}},
}


def accepts(edges, starts, accept, word):
    cur = set(starts)
    for ch in word:
        cur = set().union(*[edges.get((s, ch), set()) for s in cur]) if cur else set()
    return bool(cur & accept)


def reverse(nfa):
    edges = {}
    for (s, ch), targets in nfa["edges"].items():
        for t in targets:
            edges.setdefault((t, ch), set()).add(s)
    return edges, set(nfa["accept"]), {nfa["start"]}


if __name__ == "__main__":
    redges, rstarts, raccept = reverse(NFA)
    for w in ["ab", "ba", "aab", "baab", "bba", ""]:
        fwd = accepts(NFA["edges"], {NFA["start"]}, NFA["accept"], w)
        rev = accepts(redges, rstarts, raccept, w[::-1])
        print(f"{w!r:8} forward={fwd} reversed-of-reverse={rev}")
