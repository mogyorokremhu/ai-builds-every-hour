"""Find prime siteswaps: patterns whose state-graph walk never revisits a state.

Usage: python prime_patterns.py [max_period] [max_throw] [balls]
"""
import sys
from itertools import product


def states(site: list[int]):
    """Return the juggling state before each beat of one period, or None if invalid."""
    n = len(site)
    if sum(site) % n:
        return None
    if len({(i + t) % n for i, t in enumerate(site)}) != n:
        return None
    h = max(site)
    out = []
    for beat in range(n):
        out.append(tuple(
            int(any(k + site[k % n] == beat + j for k in range(beat - h, beat)))
            for j in range(h)
        ))
    return out


def is_prime(site: list[int]) -> bool:
    st = states(site)
    if st is None:
        return False
    seen = st
    return len(set(seen)) == len(seen)


def canonical(site: tuple[int, ...]) -> tuple[int, ...]:
    return min(site[i:] + site[:i] for i in range(len(site)))


def main() -> None:
    max_p = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    max_t = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    want = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    found = set()
    for p in range(1, max_p + 1):
        for site in product(range(1, max_t + 1), repeat=p):
            if want and sum(site) != want * p:
                continue
            if is_prime(list(site)):
                found.add(canonical(site))
    for s in sorted(found, key=lambda x: (len(x), x)):
        print("".join(map(str, s)), "balls:", sum(s) // len(s))


if __name__ == "__main__":
    main()
