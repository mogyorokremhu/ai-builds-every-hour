"""Exact Gram-Schmidt orthogonalisation (unnormalised, with fractions)."""
from fractions import Fraction


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def gram_schmidt(vectors):
    """Orthogonal basis spanning the same space; dependent vectors are dropped."""
    out = []
    for v in vectors:
        w = [Fraction(x) for x in v]
        for u in out:
            c = dot(w, u) / dot(u, u)
            w = [a - c * b for a, b in zip(w, u)]
        if any(w):
            out.append(w)
    return out


if __name__ == "__main__":
    vs = [[1, 1, 0], [1, 0, 1], [0, 1, 1], [2, 1, 1]]
    ob = gram_schmidt(vs)
    for i, a in enumerate(ob):
        for b in ob[i + 1:]:
            assert dot(a, b) == 0
        print([str(x) for x in a])
    assert len(ob) == 3
    print("orthogonal, rank", len(ob), "ok")
