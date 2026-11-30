"""Tiny regex engine: Thompson NFA construction and simulation.

Supports literals, '.', '*', '+', '?', '|', and parentheses. Full-string match.
"""
from __future__ import annotations


def to_postfix(pattern: str) -> str:
    """Convert infix regex to postfix, inserting '\x01' as explicit concatenation."""
    prec = {"|": 1, "\x01": 2, "?": 3, "*": 3, "+": 3}
    out: list[str] = []
    stack: list[str] = []
    prev = None
    for ch in pattern:
        if ch == "(":
            if prev is not None and prev not in "(|":
                _push(stack, out, "\x01", prec)
            stack.append(ch)
        elif ch == ")":
            while stack and stack[-1] != "(":
                out.append(stack.pop())
            if not stack:
                raise ValueError("unbalanced )")
            stack.pop()
        elif ch in "*+?":
            out.append(ch)
        elif ch == "|":
            _push(stack, out, "|", prec)
        else:
            if prev is not None and prev not in "(|":
                _push(stack, out, "\x01", prec)
            out.append(ch)
        prev = ch
    while stack:
        op = stack.pop()
        if op == "(":
            raise ValueError("unbalanced (")
        out.append(op)
    return "".join(out)


def _push(stack, out, op, prec):
    while stack and stack[-1] != "(" and prec[stack[-1]] >= prec[op]:
        out.append(stack.pop())
    stack.append(op)


class State:
    def __init__(self, label=None, out1=None, out2=None):
        self.label, self.out1, self.out2 = label, out1, out2  # label None = epsilon split


def build(postfix: str):
    """Return (start, accept) states for a postfix regex."""
    frags = []  # each: (start, list of (state, attr) dangling)
    for ch in postfix:
        if ch == "\x01":
            b, a = frags.pop(), frags.pop()
            _patch(a[1], b[0])
            frags.append((a[0], b[1]))
        elif ch == "|":
            b, a = frags.pop(), frags.pop()
            s = State(None, a[0], b[0])
            frags.append((s, a[1] + b[1]))
        elif ch == "?":
            a = frags.pop()
            s = State(None, a[0], None)
            frags.append((s, a[1] + [(s, "out2")]))
        elif ch == "*":
            a = frags.pop()
            s = State(None, a[0], None)
            _patch(a[1], s)
            frags.append((s, [(s, "out2")]))
        elif ch == "+":
            a = frags.pop()
            s = State(None, a[0], None)
            _patch(a[1], s)
            frags.append((a[0], [(s, "out2")]))
        else:
            s = State(ch)
            frags.append((s, [(s, "out1")]))
    if len(frags) != 1:
        raise ValueError("bad pattern")
    start, dangling = frags[0]
    accept = State("\x00accept")
    _patch(dangling, accept)
    return start, accept


def _patch(dangling, target):
    for s, attr in dangling:
        setattr(s, attr, target)


def _closure(states):
    seen, stack = set(), list(states)
    while stack:
        s = stack.pop()
        if id(s) in seen:
            continue
        seen.add(id(s))
        if s.label is None:
            stack.extend(x for x in (s.out1, s.out2) if x is not None)
    return [s for s in _all(states, seen)]


def _all(states, seen):
    res, stack, done = [], list(states), set()
    while stack:
        s = stack.pop()
        if id(s) in done:
            continue
        done.add(id(s))
        res.append(s)
        if s.label is None:
            stack.extend(x for x in (s.out1, s.out2) if x is not None)
    return res


def matches(pattern: str, text: str) -> bool:
    start, accept = build(to_postfix(pattern))
    current = _closure([start])
    for ch in text:
        nxt = [s.out1 for s in current if s.label is not None and s.label != "\x00accept" and (s.label == "." or s.label == ch)]
        current = _closure(nxt)
        if not current:
            return False
    return any(s is accept for s in current)


if __name__ == "__main__":
    cases = [("a(b|c)*d", "abcbd", True), ("a(b|c)*d", "abxd", False), ("ab?c", "ac", True),
             ("ab+c", "ac", False), ("ab+c", "abbbc", True), (".*x", "yyyx", True), ("a|b", "", False),
             ("(ab)*", "", True), ("(ab)*", "ababab", True), ("(ab)*", "aba", False)]
    for p, t, want in cases:
        got = matches(p, t)
        assert got == want, (p, t, got)
        print(f"{p!r:12} {t!r:9} -> {got}")
    print("ok")
