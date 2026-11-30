"""Brzozowski derivatives: regex matching by repeatedly differentiating the regex."""
from dataclasses import dataclass


class R: pass
@dataclass(frozen=True)
class Empty(R): pass
@dataclass(frozen=True)
class Eps(R): pass
@dataclass(frozen=True)
class Chr(R): c: str
@dataclass(frozen=True)
class Alt(R): a: R; b: R
@dataclass(frozen=True)
class Seq(R): a: R; b: R
@dataclass(frozen=True)
class Star(R): a: R


def alt(a, b):
    if isinstance(a, Empty): return b
    if isinstance(b, Empty): return a
    return a if a == b else Alt(a, b)


def seq(a, b):
    if isinstance(a, Empty) or isinstance(b, Empty): return Empty()
    if isinstance(a, Eps): return b
    if isinstance(b, Eps): return a
    return Seq(a, b)


def nullable(r):
    if isinstance(r, (Eps, Star)): return True
    if isinstance(r, Alt): return nullable(r.a) or nullable(r.b)
    if isinstance(r, Seq): return nullable(r.a) and nullable(r.b)
    return False


def deriv(r, c):
    if isinstance(r, Chr): return Eps() if r.c == c else Empty()
    if isinstance(r, Alt): return alt(deriv(r.a, c), deriv(r.b, c))
    if isinstance(r, Seq):
        d = seq(deriv(r.a, c), r.b)
        return alt(d, deriv(r.b, c)) if nullable(r.a) else d
    if isinstance(r, Star): return seq(deriv(r.a, c), r)
    return Empty()


def matches(r, s):
    for c in s:
        r = deriv(r, c)
    return nullable(r)


if __name__ == "__main__":
    ab_star_a = Seq(Star(Alt(Chr("a"), Chr("b"))), Seq(Chr("a"), Chr("b")))  # (a|b)*ab
    for w, want in [("ab", True), ("bbab", True), ("aba", False), ("", False)]:
        assert matches(ab_star_a, w) == want, w
    print("ok")
