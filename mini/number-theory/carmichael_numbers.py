"""Carmichael numbers: composites that pass the Fermat test for every coprime base.

Uses Korselt's criterion: n is Carmichael iff n is squarefree, composite, and
(p - 1) divides (n - 1) for every prime p dividing n.   python carmichael_numbers.py 3000
"""
import sys


def factorize(n: int) -> dict[int, int]:
    """Prime factorization as {prime: exponent}."""
    f: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def is_carmichael(n: int) -> bool:
    """Korselt's criterion."""
    if n < 3 or n % 2 == 0:
        return False
    f = factorize(n)
    if len(f) < 3 or any(e > 1 for e in f.values()):
        return False
    return all((n - 1) % (p - 1) == 0 for p in f)


def carmichaels(limit: int) -> list[int]:
    return [n for n in range(3, limit + 1, 2) if is_carmichael(n)]


if __name__ == "__main__":
    lim = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
    for n in carmichaels(lim):
        print(n, "=", " * ".join(map(str, factorize(n))))
