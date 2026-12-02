"""Generate primitive Pythagorean triples with Euclid's formula."""
import sys
from math import gcd


def primitive_triples(max_c: int) -> list[tuple[int, int, int]]:
    """All primitive triples (a, b, c) with a < b and c <= max_c, sorted by c."""
    out = []
    m = 2
    while m * m + 1 <= max_c:
        for n in range(1, m):
            if (m - n) % 2 == 1 and gcd(m, n) == 1:
                c = m * m + n * n
                if c <= max_c:
                    a, b = sorted((m * m - n * n, 2 * m * n))
                    out.append((a, b, c))
        m += 1
    return sorted(out, key=lambda t: (t[2], t[0]))


def is_triple(a: int, b: int, c: int) -> bool:
    return a * a + b * b == c * c


if __name__ == "__main__":
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    for t in primitive_triples(limit):
        assert is_triple(*t)
        print(t)
