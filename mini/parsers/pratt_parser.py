"""Pratt (top-down operator precedence) parser: expression -> AST -> value."""
import re

BINARY = {"+": (10, 11), "-": (10, 11), "*": (20, 21), "/": (20, 21), "%": (20, 21), "^": (31, 30)}


def tokenize(src: str) -> list[str]:
    toks = re.findall(r"\d+\.?\d*|[a-z]+|[-+*/%^(),]", src)
    if "".join(toks) != re.sub(r"\s+", "", src):
        raise ValueError("bad character in input")
    return toks


class Parser:
    def __init__(self, src: str):
        self.toks, self.i = tokenize(src), 0

    def peek(self):
        return self.toks[self.i] if self.i < len(self.toks) else None

    def next(self):
        t = self.peek()
        self.i += 1
        return t

    def expr(self, min_bp: int = 0):
        t = self.next()
        if t is None:
            raise ValueError("unexpected end")
        if t == "(":
            lhs = self.expr()
            if self.next() != ")":
                raise ValueError("expected )")
        elif t == "-":
            lhs = ("neg", self.expr(25))
        elif re.fullmatch(r"\d+\.?\d*", t):
            lhs = float(t) if "." in t else int(t)
        elif t.isalpha():
            if self.peek() == "(":
                self.next()
                args = [self.expr()]
                while self.peek() == ",":
                    self.next()
                    args.append(self.expr())
                if self.next() != ")":
                    raise ValueError("expected )")
                lhs = ("call", t, args)
            else:
                lhs = ("var", t)
        else:
            raise ValueError(f"unexpected {t!r}")
        while (op := self.peek()) in BINARY:
            lbp, rbp = BINARY[op]
            if lbp < min_bp:
                break
            self.next()
            lhs = (op, lhs, self.expr(rbp))
        return lhs


def parse(src: str):
    p = Parser(src)
    tree = p.expr()
    if p.peek() is not None:
        raise ValueError(f"trailing {p.peek()!r}")
    return tree


FUNCS = {"max": max, "min": min, "abs": abs, "sqrt": lambda x: x ** 0.5}


def evaluate(t, env=None):
    env = env or {}
    if isinstance(t, (int, float)):
        return t
    k = t[0]
    if k == "neg":
        return -evaluate(t[1], env)
    if k == "var":
        return env[t[1]]
    if k == "call":
        return FUNCS[t[1]](*[evaluate(a, env) for a in t[2]])
    a, b = evaluate(t[1], env), evaluate(t[2], env)
    return {"+": a + b, "-": a - b, "*": a * b, "/": a / b if b else float("inf"), "%": a % b if b else 0, "^": a ** b}[k]


if __name__ == "__main__":
    cases = {"1+2*3": 7, "2^3^2": 512, "-2^2": -4, "(1+2)*3": 9, "10-4-3": 3, "max(1,2*5,3)+x": 14, "7%4*2": 6}
    for s, want in cases.items():
        got = evaluate(parse(s), {"x": 4})
        assert got == want, (s, got, want)
        print(f"{s:18} = {got}")
    print("pratt ok")
