"""DFA product construction: intersection and union of two DFAs. Run: python dfa_product.py"""
from __future__ import annotations
from itertools import product

Delta = dict


def make_dfa(start, accepting, delta):
    return {"start": start, "accepting": set(accepting), "delta": delta}


def run(d, word: str) -> bool:
    s = d["start"]
    for ch in word:
        s = d["delta"].get((s, ch))
        if s is None:
            return False
    return s in d["accepting"]


def states_of(d):
    out = {d["start"]}
    for (s, _), t in d["delta"].items():
        out.add(s)
        out.add(t)
    return out


def combine(a, b, alphabet: str, mode: str):
    """mode 'and' -> intersection, 'or' -> union."""
    delta = {}
    for p, q in product(states_of(a), states_of(b)):
        for ch in alphabet:
            ta, tb = a["delta"].get((p, ch)), b["delta"].get((q, ch))
            if ta is not None and tb is not None:
                delta[((p, q), ch)] = (ta, tb)
    accepting = {
        (p, q)
        for p, q in product(states_of(a), states_of(b))
        if ((p in a["accepting"]) and (q in b["accepting"]) if mode == "and"
            else (p in a["accepting"]) or (q in b["accepting"]))
    }
    return make_dfa((a["start"], b["start"]), accepting, delta)


def mod_dfa(n: int, r: int = 0):
    """Binary numbers congruent to r mod n."""
    return make_dfa(0, [r], {(s, b): (s * 2 + int(b)) % n for s in range(n) for b in "01"})


if __name__ == "__main__":
    d2, d3 = mod_dfa(2), mod_dfa(3)
    both = combine(d2, d3, "01", "and")
    either = combine(d2, d3, "01", "or")
    for n in range(0, 13):
        w = format(n, "b")
        print(f"{n:2d} {w:>5} div2={run(d2, w)!s:5} div3={run(d3, w)!s:5} and={run(both, w)!s:5} or={run(either, w)}")
    assert all(run(both, format(n, "b")) == (n % 6 == 0) for n in range(200))
    assert all(run(either, format(n, "b")) == (n % 2 == 0 or n % 3 == 0) for n in range(200))
    print("product construction verified for 0..199")
