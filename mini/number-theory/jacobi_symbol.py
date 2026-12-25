"""Jacobi symbol (a/n) for odd n > 0, plus the Solovay-Strassen primality test.

python jacobi_symbol.py 1001 9907
"""
import random
import sys


def jacobi(a: int, n: int) -> int:
    """Jacobi symbol using quadratic reciprocity; n must be odd and positive."""
    if n <= 0 or n % 2 == 0:
        raise ValueError("n must be odd and positive")
    a %= n
    result = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def solovay_strassen(n: int, rounds: int = 20, rng=random) -> bool:
    """Probabilistic primality test: error chance at most 2**-rounds."""
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    for _ in range(rounds):
        a = rng.randrange(2, n)
        j = jacobi(a, n)
        if j == 0 or pow(a, (n - 1) // 2, n) != j % n:
            return False
    return True


if __name__ == "__main__":
    for arg in sys.argv[1:] or ["1001", "9907"]:
        n = int(arg)
        print(n, "probably prime" if solovay_strassen(n) else "composite", "| (2/n) =", jacobi(2, n))
