"""Egyptian fractions: write p/q as a sum of distinct unit fractions (greedy algorithm)."""
from fractions import Fraction


def egyptian(p: int, q: int) -> list[int]:
    f = Fraction(p, q)
    out: list[int] = []
    while f > 0:
        d = -(-f.denominator // f.numerator)  # ceil(1/f)
        out.append(d)
        f -= Fraction(1, d)
    return out


if __name__ == "__main__":
    for p, q in [(4, 13), (5, 6), (6, 7), (2, 3)]:
        ds = egyptian(p, q)
        assert sum(Fraction(1, d) for d in ds) == Fraction(p, q)
        print(f"{p}/{q} = " + " + ".join(f"1/{d}" for d in ds))
    print("ok")
