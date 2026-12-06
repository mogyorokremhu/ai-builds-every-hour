"""Padovan and Perrin sequences and the plastic number."""


def padovan(n: int) -> list[int]:
    """P(0..n-1): P(0)=P(1)=P(2)=1, P(k)=P(k-2)+P(k-3)."""
    p = [1, 1, 1]
    while len(p) < n:
        p.append(p[-2] + p[-3])
    return p[:n]


def perrin(n: int) -> list[int]:
    """Perrin: 3, 0, 2, then R(k)=R(k-2)+R(k-3)."""
    r = [3, 0, 2]
    while len(r) < n:
        r.append(r[-2] + r[-3])
    return r[:n]


if __name__ == "__main__":
    assert padovan(10) == [1, 1, 1, 2, 2, 3, 4, 5, 7, 9]
    assert perrin(10) == [3, 0, 2, 3, 2, 5, 5, 7, 10, 12]
    p = padovan(200)
    plastic = p[-1] / p[-2]
    assert abs(plastic ** 3 - plastic - 1) < 1e-12
    # Perrin pseudoprimes: n | R(n) for primes n
    r = perrin(60)
    assert all(r[q] % q == 0 for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29))
    print("plastic number ~", round(plastic, 10))
