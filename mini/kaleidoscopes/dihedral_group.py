"""Enumerate the dihedral group D_n of a kaleidoscope: n rotations plus n reflections."""


def group(n: int) -> list[tuple[str, int]]:
    """Elements as ('r', k) rotation by k*360/n, or ('s', k) reflection then rotation k."""
    return [("r", k) for k in range(n)] + [("s", k) for k in range(n)]


def compose(a: tuple[str, int], b: tuple[str, int], n: int) -> tuple[str, int]:
    """Apply b first, then a."""
    (ta, ka), (tb, kb) = a, b
    if ta == "r":
        return (tb, (ka + kb) % n) if tb == "r" else ("s", (ka + kb) % n)
    return ("s", (ka - kb) % n) if tb == "r" else ("r", (ka - kb) % n)


if __name__ == "__main__":
    n = 6
    g = group(n)
    assert len(g) == 2 * n
    assert all(compose(x, y, n) in g for x in g for y in g)
    assert all(compose(("s", k), ("s", k), n) == ("r", 0) for k in range(n))  # reflections are involutions
    print(f"D_{n} has {len(g)} elements, closed under composition")
    print("ok")
