"""Area and shape after repeatedly folding a square sheet in half."""
from __future__ import annotations


def folded_dims(side: float, folds: int) -> tuple[float, float]:
    """Width/height after alternately folding in half (width first)."""
    w = h = side
    for i in range(folds):
        if i % 2 == 0:
            w /= 2
        else:
            h /= 2
    return w, h


def layers(folds: int) -> int:
    return 2 ** folds


if __name__ == "__main__":
    for n in range(0, 7):
        w, h = folded_dims(1.0, n)
        print(f"{n} folds: {w:.4f} x {h:.4f}, area {w*h:.5f}, layers {layers(n)}")
        assert abs(w * h * layers(n) - 1.0) < 1e-12
    print("ok")
