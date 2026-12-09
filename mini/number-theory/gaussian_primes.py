"""Gaussian primes: classify a+bi and list those in a small box (python gaussian_primes.py 6)."""
import sys


def is_prime(n: int) -> bool:
    """Trial-division primality for ordinary integers."""
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


def is_gaussian_prime(a: int, b: int) -> bool:
    """True if a+bi is a Gaussian prime."""
    if a == 0:
        return abs(b) % 4 == 3 and is_prime(abs(b))
    if b == 0:
        return abs(a) % 4 == 3 and is_prime(abs(a))
    return is_prime(a * a + b * b)


if __name__ == "__main__":
    r = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    for b in range(r, -r - 1, -1):
        print("".join("#" if is_gaussian_prime(a, b) else "." for a in range(-r, r + 1)))
    assert is_gaussian_prime(1, 1) and not is_gaussian_prime(5, 0) and is_gaussian_prime(3, 0)
