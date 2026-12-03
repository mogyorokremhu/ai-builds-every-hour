"""ISO A-series paper: halving by folding keeps the sqrt(2) aspect ratio."""
import math


def a_size(n: int):
    """Return (width, height) in mm of A<n>, from A0 = 841 x 1189."""
    w, h = 841.0, 1189.0
    for _ in range(n):
        w, h = h / 2, w
    return round(w, 1), round(h, 1)


if __name__ == "__main__":
    for n in range(0, 7):
        w, h = a_size(n)
        print("A%d: %6.1f x %6.1f  ratio %.4f" % (n, w, h, h / w))
    print("sqrt(2) =", round(math.sqrt(2), 4))
