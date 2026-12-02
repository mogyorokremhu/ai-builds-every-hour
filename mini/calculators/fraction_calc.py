"""Exact fraction calculator: parse 'a/b op c/d' and show a continued fraction."""
import sys
from fractions import Fraction


def continued_fraction(f: Fraction) -> list[int]:
    """Continued fraction expansion [a0; a1, a2, ...]."""
    n, d = f.numerator, f.denominator
    out = []
    while d:
        q = n // d
        out.append(q)
        n, d = d, n - q * d
    return out


def calc(a: str, op: str, b: str) -> Fraction:
    x, y = Fraction(a), Fraction(b)
    return {"+": x + y, "-": x - y, "*": x * y, "/": x / y}[op]


if __name__ == "__main__":
    args = sys.argv[1:] or ["1/3", "+", "2/7"]
    r = calc(*args)
    print(f"{' '.join(args)} = {r} = {float(r):.6f}  cf={continued_fraction(r)}")
