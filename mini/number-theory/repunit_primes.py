"""Repunits R(n) = (10^n - 1)/9 and their small prime factors."""
import sys


def repunit(n: int) -> int:
    return (10 ** n - 1) // 9


def is_prime(n: int) -> bool:
    """Deterministic Miller-Rabin for n < 3.3e24, probabilistic beyond."""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def small_factors(n: int, bound: int = 10000) -> list[int]:
    out, p = [], 2
    while p <= bound and p * p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


if __name__ == "__main__":
    top = int(sys.argv[1]) if len(sys.argv) > 1 else 24
    for k in range(2, top + 1):
        r = repunit(k)
        print(k, "prime" if is_prime(r) else small_factors(r))
