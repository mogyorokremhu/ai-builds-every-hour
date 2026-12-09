"""Torus knot T(p,q): crossing number, genus and Alexander polynomial."""
from math import gcd


def poly_mul(a: list[int], b: list[int]) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def poly_divmod(n: list[int], d: list[int]) -> tuple[list[int], list[int]]:
    """Divide integer polynomials (coefficients lowest degree first); d must be monic."""
    n = n[:]
    q = [0] * max(1, len(n) - len(d) + 1)
    for i in range(len(n) - len(d), -1, -1):
        c = n[i + len(d) - 1] // d[-1]
        q[i] = c
        for j, y in enumerate(d):
            n[i + j] -= c * y
    return q, n


def mono(k: int) -> list[int]:
    """t^k - 1."""
    return [-1] + [0] * (k - 1) + [1]


def alexander(p: int, q: int) -> list[int]:
    """(t^pq - 1)(t - 1) / ((t^p - 1)(t^q - 1)), lowest degree first."""
    num = poly_mul(mono(p * q), mono(1))
    quo, rem = poly_divmod(num, poly_mul(mono(p), mono(q)))
    assert not any(rem), "not divisible"
    return quo


def info(p: int, q: int) -> dict:
    if gcd(p, q) != 1 or min(p, q) < 2:
        raise ValueError("need coprime p, q >= 2 for a nontrivial knot")
    return {"crossings": min(p * (q - 1), q * (p - 1)), "genus": (p - 1) * (q - 1) // 2, "alexander": alexander(p, q)}


if __name__ == "__main__":
    assert info(2, 3)["alexander"] == [1, -1, 1]          # trefoil
    assert info(2, 5)["genus"] == 2 and info(3, 4)["crossings"] == 8
    for p, q in [(2, 3), (2, 5), (3, 4), (3, 5)]:
        i = info(p, q)
        print(f"T({p},{q}): crossings {i['crossings']}, genus {i['genus']}, Alexander coeffs {i['alexander']}")
