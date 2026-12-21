"""Fold-and-cut: a symmetric hole from n folds of a square, and how many cut copies appear."""
from __future__ import annotations


def copies_after_folds(folds: int) -> int:
    """Each fold doubles the layers, so one cut makes 2**folds copies of its outline."""
    if folds < 0:
        raise ValueError("folds must be >= 0")
    return 2 ** folds


def mirrored(points: list[tuple[float, float]], axis: str) -> list[tuple[float, float]]:
    """Reflect a cut outline across the vertical (x = 0) or horizontal (y = 0) fold line."""
    if axis == "v":
        return [(-x, y) for x, y in points]
    if axis == "h":
        return [(x, -y) for x, y in points]
    raise ValueError("axis must be 'v' or 'h'")


def unfold(points: list[tuple[float, float]], folds: str) -> list[list[tuple[float, float]]]:
    """Unfold a cut in the top-right quadrant through a sequence of 'v'/'h' folds."""
    shapes = [points]
    for axis in folds:
        shapes += [mirrored(s, axis) for s in shapes]
    return shapes


if __name__ == "__main__":
    tri = [(1, 1), (3, 1), (1, 3)]
    out = unfold(tri, "vh")
    print(len(out), "shapes after folds 'vh' (expected", copies_after_folds(2), ")")
    for s in out:
        print(s)
