"""Möbius function, Mertens function and squarefree numbers via a linear sieve."""
import sys


def mobius_table(n: int) -> list[int]:
    """mu(k) for k in 0..n (mu(0) = 0) using a linear sieve."""
    mu = [0] * (n + 1)
    if n >= 1:
        mu[1] = 1
    primes: list[int] = []
    composite = [False] * (n + 1)
    for i in range(2, n + 1):
        if not composite[i]:
            primes.append(i)
            mu[i] = -1
        for p in primes:
            if i * p > n:
                break
            composite[i * p] = True
            if i % p == 0:
                mu[i * p] = 0
                break
            mu[i * p] = -mu[i]
    return mu


def mertens(n: int) -> int:
    """M(n) = sum of mu(k) for k <= n."""
    return sum(mobius_table(n))


def squarefree(limit: int) -> list[int]:
    mu = mobius_table(limit)
    return [k for k in range(1, limit + 1) if mu[k] != 0]


if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    mu = mobius_table(n)
    print("mu:", mu[1:])
    print("M(%d) = %d" % (n, mertens(n)))
    print("squarefree:", squarefree(n))
