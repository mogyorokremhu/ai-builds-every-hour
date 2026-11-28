"""Thompson construction: regex (| * + ? () and concatenation) -> NFA, then simulate."""
from __future__ import annotations


def _to_postfix(rx: str) -> list[str]:
    out, ops, prev_atom = [], [], False
    prec = {"|": 1, ".": 2}
    def flush(minp):
        while ops and ops[-1] != "(" and prec[ops[-1]] >= minp:
            out.append(ops.pop())
    for ch in rx:
        if ch == "(":
            if prev_atom:
                flush(2); ops.append(".")
            ops.append("("); prev_atom = False
        elif ch == ")":
            flush(0); ops.pop(); prev_atom = True
        elif ch == "|":
            flush(1); ops.append("|"); prev_atom = False
        elif ch in "*+?":
            out.append(ch)
        else:
            if prev_atom:
                flush(2); ops.append(".")
            out.append(ch); prev_atom = True
    flush(0)
    return out


class NFA:
    def __init__(self):
        self.eps: dict[int, list[int]] = {}
        self.sym: dict[int, list[tuple[str, int]]] = {}
        self.n = 0

    def new(self) -> int:
        self.n += 1
        return self.n - 1


def compile_regex(rx: str) -> tuple[NFA, int, int]:
    nfa, stack = NFA(), []
    def e(a, b): nfa.eps.setdefault(a, []).append(b)
    for t in _to_postfix(rx):
        if t == ".":
            (s2, f2), (s1, f1) = stack.pop(), stack.pop(); e(f1, s2); stack.append((s1, f2))
        elif t == "|":
            (s2, f2), (s1, f1) = stack.pop(), stack.pop()
            s, f = nfa.new(), nfa.new(); e(s, s1); e(s, s2); e(f1, f); e(f2, f); stack.append((s, f))
        elif t in "*+?":
            s1, f1 = stack.pop(); s, f = nfa.new(), nfa.new(); e(s, s1); e(f1, f)
            if t in "*?": e(s, f)
            if t in "*+": e(f1, s1)
            stack.append((s, f))
        else:
            s, f = nfa.new(), nfa.new(); nfa.sym.setdefault(s, []).append((t, f)); stack.append((s, f))
    s, f = stack.pop()
    return nfa, s, f


def matches(rx: str, text: str) -> bool:
    nfa, start, final = compile_regex(rx)
    def closure(states):
        seen, st = set(states), list(states)
        while st:
            for t in nfa.eps.get(st.pop(), []):
                if t not in seen:
                    seen.add(t); st.append(t)
        return seen
    cur = closure({start})
    for ch in text:
        cur = closure({t for s in cur for c, t in nfa.sym.get(s, []) if c == ch})
    return final in cur


if __name__ == "__main__":
    for rx, txt in [("a(b|c)*d", "abcbd"), ("a(b|c)*d", "abx"), ("ab?c+", "ac"), ("(ab)+", "abab"), ("(ab)+", "")]:
        print(f"{rx!r:12} {txt!r:8} -> {matches(rx, txt)}")
