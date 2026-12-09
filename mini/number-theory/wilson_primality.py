"""Wilson's theorem: n is prime iff (n-1)! = -1 (mod n) (python wilson_primality.py 2 30)."""
import sys


def wilson_is_prime(n: int) -> bool:
    """Primality test via Wilson's theorem (O(n), for demonstration only)."""
    if n < 2:
        return False
    f = 1
    for k in range(2, n):
        f = f * k % n
    return f == n - 1


def main(argv: list[str]) -> None:
    lo, hi = (int(argv[1]), int(argv[2])) if len(argv) > 2 else (2, 50)
    print([n for n in range(lo, hi + 1) if wilson_is_prime(n)])


if __name__ == "__main__":
    main(sys.argv)
