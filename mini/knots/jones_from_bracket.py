"""Jones polynomial from a Kauffman bracket: V(t) = (-A^3)^(-w) <K> with t = A^-4."""


def jones(bracket: dict[int, int], writhe: int) -> dict[float, int]:
    """bracket maps A-exponent -> coefficient. Returns t-exponent -> coefficient."""
    out: dict[float, int] = {}
    sign = -1 if writhe % 2 else 1          # (-1)^(-w)
    for e, c in bracket.items():
        ea = e - 3 * writhe                 # A-exponent after multiplying by A^(-3w)
        if ea % 4:
            raise ValueError("bracket is not from a knot diagram with this writhe")
        out[-ea // 4] = out.get(-ea // 4, 0) + sign * c
    return {k: v for k, v in sorted(out.items()) if v}


if __name__ == "__main__":
    trefoil = {-7: 1, -3: -1, 5: -1}
    v = jones(trefoil, 3)
    assert v == {1: 1, 3: 1, 4: -1}, v
    print("right-handed trefoil:", " + ".join(f"{c}t^{k}" for k, c in v.items()))
    print("V(1) =", sum(v.values()), "(must be 1 for a knot)")
    assert sum(v.values()) == 1
