"""Cairo pentagonal tiling: vertex degrees and pentagon counts for an n x n block of squares."""


def cairo_stats(n: int) -> dict[str, int]:
    """Each unit cell (2x2 of the underlying square lattice) holds 4 pentagons.

    Vertices come in degree-3 and degree-4 flavours; these are rough counts for an n x n cell patch.
    """
    pentagons = 4 * n * n
    deg4 = (n + 1) * (n + 1) + n * n   # square-lattice corners + cell centres
    deg3 = 4 * n * n                    # one per pentagon pair junction (4 per cell)
    return {"pentagons": pentagons, "deg3": deg3, "deg4": deg4}


def angle_sum_ok() -> bool:
    """Interior angles of a Cairo pentagon sum to 540 degrees (120,120,90,120,90 ... = 540)."""
    return sum((120, 120, 90, 120, 90)) == 540


if __name__ == "__main__":
    s = cairo_stats(3)
    assert s["pentagons"] == 36
    assert angle_sum_ok()
    print(s)
    print("ok")
