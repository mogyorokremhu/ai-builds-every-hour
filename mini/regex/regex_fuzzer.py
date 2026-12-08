"""Random regex + string generator; cross-checks Python re against a tiny backtracking matcher."""
import random
import re


def gen_regex(rng: random.Random, depth: int = 3) -> str:
    if depth == 0 or rng.random() < 0.3:
        return rng.choice("ab.")
    kind = rng.choice(["cat", "alt", "star", "plus", "opt"])
    if kind == "cat":
        return gen_regex(rng, depth - 1) + gen_regex(rng, depth - 1)
    if kind == "alt":
        return "(" + gen_regex(rng, depth - 1) + "|" + gen_regex(rng, depth - 1) + ")"
    return "(" + gen_regex(rng, depth - 1) + ")" + {"star": "*", "plus": "+", "opt": "?"}[kind]


def parse(p: str):
    """Parse to AST: ('lit',c) ('any',) ('cat',[..]) ('alt',[..]) ('rep',node,min,max)."""
    pos = 0

    def alt():
        nonlocal pos
        parts = [cat()]
        while pos < len(p) and p[pos] == '|':
            pos += 1; parts.append(cat())
        return parts[0] if len(parts) == 1 else ('alt', parts)

    def cat():
        nonlocal pos
        items = []
        while pos < len(p) and p[pos] not in '|)':
            a = atom()
            while pos < len(p) and p[pos] in '*+?':
                a = ('rep', a, {'*': 0, '+': 1, '?': 0}[p[pos]], 1 if p[pos] == '?' else None); pos += 1
            items.append(a)
        return ('cat', items)

    def atom():
        nonlocal pos
        c = p[pos]; pos += 1
        if c == '(':
            n = alt(); pos += 1; return n
        return ('any',) if c == '.' else ('lit', c)

    return alt()


def match(node, s, i, k):
    """Continuation-passing matcher: calls k(j) for each possible end j."""
    t = node[0]
    if t == 'lit':
        return i < len(s) and s[i] == node[1] and k(i + 1)
    if t == 'any':
        return i < len(s) and k(i + 1)
    if t == 'cat':
        def go(idx, j):
            return k(j) if idx == len(node[1]) else match(node[1][idx], s, j, lambda m: go(idx + 1, m))
        return go(0, i)
    if t == 'alt':
        return any(match(n, s, i, k) for n in node[1])
    _, sub, lo, hi = node
    def rep(count, j):
        if count >= lo and k(j):
            return True
        if hi is not None and count >= hi:
            return False
        return match(sub, s, j, lambda m: (m != j or count < lo) and rep(count + 1, m))
    return rep(0, i)


def full_match(p: str, s: str) -> bool:
    return bool(match(parse(p), s, 0, lambda j: j == len(s)))


if __name__ == '__main__':
    rng = random.Random(7)
    checked = 0
    for _ in range(400):
        rx = gen_regex(rng)
        for _ in range(8):
            s = ''.join(rng.choice('ab') for _ in range(rng.randint(0, 6)))
            assert full_match(rx, s) == bool(re.fullmatch(rx, s)), (rx, s)
            checked += 1
    print(f"{checked} random (regex, string) pairs agree with re")
