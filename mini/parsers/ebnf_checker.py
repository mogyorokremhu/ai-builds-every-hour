"""Tiny EBNF-ish grammar interpreter: parse a grammar string, then recognise inputs by backtracking.

Grammar syntax: ``rule = alt | alt ;`` with 'literals', [a-z] classes, (groups), ?, *, + and rule refs.
"""
import re


class Grammar:
    def __init__(self, text: str):
        self.rules: dict[str, list] = {}
        for stmt in text.split(";"):
            if stmt.strip():
                name, _, body = stmt.partition("=")
                self.rules[name.strip()] = self._alts(self._tokens(body))
        self.start = next(iter(self.rules))

    @staticmethod
    def _tokens(body: str) -> list[str]:
        return re.findall(r"'(?:[^'\\]|\\.)*'|\[[^\]]+\]|[A-Za-z_]\w*|[|()?*+]", body)

    def _alts(self, toks: list[str]):
        pos = [0]

        def alts():
            out = [seq()]
            while pos[0] < len(toks) and toks[pos[0]] == "|":
                pos[0] += 1
                out.append(seq())
            return ("alt", out)

        def seq():
            items = []
            while pos[0] < len(toks) and toks[pos[0]] not in "|)":
                items.append(post())
            return ("seq", items)

        def post():
            a = atom()
            while pos[0] < len(toks) and toks[pos[0]] in ("?", "*", "+"):
                a = (toks[pos[0]], a)
                pos[0] += 1
            return a

        def atom():
            t = toks[pos[0]]
            pos[0] += 1
            if t == "(":
                a = alts()
                pos[0] += 1
                return a
            if t[0] == "'":
                return ("lit", t[1:-1].replace("\\'", "'"))
            if t[0] == "[":
                return ("cls", re.compile(t))
            return ("ref", t)

        return alts()

    def _m(self, node, s, i):
        """Yield every end position where ``node`` can match starting at i."""
        k = node[0]
        if k == "lit":
            if s.startswith(node[1], i):
                yield i + len(node[1])
        elif k == "cls":
            if i < len(s) and node[1].match(s[i]):
                yield i + 1
        elif k == "ref":
            yield from self._m(self.rules[node[1]], s, i)
        elif k == "alt":
            for a in node[1]:
                yield from self._m(a, s, i)
        elif k == "seq":
            def go(idx, j):
                if idx == len(node[1]):
                    yield j
                else:
                    for e in self._m(node[1][idx], s, j):
                        yield from go(idx + 1, e)
            yield from go(0, i)
        elif k == "?":
            yield from self._m(node[1], s, i)
            yield i
        elif k in ("*", "+"):
            def rep(j, n):
                if n or k == "*":
                    yield j
                for e in self._m(node[1], s, j):
                    if e > j:
                        yield from rep(e, n + 1)
            yield from rep(i, 0)

    def matches(self, s: str, rule: str | None = None) -> bool:
        return any(e == len(s) for e in self._m(("ref", rule or self.start), s, 0))


if __name__ == "__main__":
    g = Grammar("""expr = term (('+' | '-') term)* ;
                   term = factor (('*' | '/') factor)* ;
                   factor = num | '(' expr ')' ;
                   num = [0-9]+ ('.' [0-9]+)? ;""")
    for ok in ("1", "1+2*3", "(1+2)*3.5", "((4))", "10/2-1"):
        assert g.matches(ok), ok
    for bad in ("", "1+", "(1", "1..2", "*3", "1 + 2"):
        assert not g.matches(bad), bad
    ident = Grammar("id = [a-z_] ([a-z0-9_])* ;")
    assert ident.matches("foo_1") and not ident.matches("1foo")
    print("ebnf_checker ok")
