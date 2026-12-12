"""Tiny regex -> NFA (Thompson) simulator supporting literals, '.', '*', '|' and parentheses."""


def parse(p):
    """Return an AST via recursive descent: alt -> seq ('|' seq)*."""
    pos = 0

    def alt():
        nonlocal pos
        node = seq()
        while pos < len(p) and p[pos] == "|":
            pos += 1
            node = ("alt", node, seq())
        return node

    def seq():
        nonlocal pos
        node = ("eps",)
        while pos < len(p) and p[pos] not in "|)":
            node = ("cat", node, star())
        return node

    def star():
        nonlocal pos
        a = atom()
        while pos < len(p) and p[pos] == "*":
            pos += 1
            a = ("star", a)
        return a

    def atom():
        nonlocal pos
        c = p[pos]
        pos += 1
        if c == "(":
            n = alt()
            pos += 1  # ')'
            return n
        return ("any",) if c == "." else ("lit", c)

    return alt()


def matches(ast, s):
    """Match the whole string by tracking the set of reachable positions (NFA simulation)."""

    def go(node, starts):
        k = node[0]
        if k == "eps":
            return starts
        if k == "lit":
            return {i + 1 for i in starts if i < len(s) and s[i] == node[1]}
        if k == "any":
            return {i + 1 for i in starts if i < len(s)}
        if k == "cat":
            return go(node[2], go(node[1], starts))
        if k == "alt":
            return go(node[1], starts) | go(node[2], starts)
        seen, front = set(starts), set(starts)
        while front:
            front = go(node[1], front) - seen
            seen |= front
        return seen

    return len(s) in go(ast, {0})


if __name__ == "__main__":
    ast = parse("a(b|c)*d.")
    for t in ["abcbdx", "ad", "abx", "acbcbdz"]:
        print(t, matches(ast, t))
