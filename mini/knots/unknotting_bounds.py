"""Lower/upper bounds on unknotting number from crossing number and genus.

Known: u(K) <= (c-1)/2 for a knot with c crossings (any minimal diagram), and u(K) >= 1 for nontrivial.
Torus knots T(p,q): u = (p-1)(q-1)/2 (Kronheimer-Mrowka).
"""
from math import gcd


def upper_bound(crossings: int) -> int:
    """Simple upper bound on unknotting number from a diagram's crossing count."""
    return max(0, (crossings - 1) // 2)


def torus_unknotting(p: int, q: int) -> int:
    if gcd(p, q) != 1:
        raise ValueError("T(p,q) is a knot only when gcd(p,q)=1")
    return (p - 1) * (q - 1) // 2


if __name__ == "__main__":
    for name, c in [("trefoil", 3), ("figure-eight", 4), ("cinquefoil", 5), ("stevedore", 6)]:
        print(f"{name:13} c={c}  u <= {upper_bound(c)}")
    for p, q in [(2, 3), (2, 5), (3, 4), (3, 5)]:
        print(f"T({p},{q}) unknotting number = {torus_unknotting(p, q)}")
