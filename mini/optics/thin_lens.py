"""Thin lens equation: 1/f = 1/do + 1/di, with magnification."""
import sys


def image(f: float, do: float) -> tuple[float, float]:
    """Return (image distance, magnification) for focal length f, object distance do."""
    if do == f:
        raise ValueError("object at focal point: image at infinity")
    di = 1 / (1 / f - 1 / do)
    return di, -di / do


if __name__ == "__main__":
    f = float(sys.argv[1]) if len(sys.argv) > 1 else 10.0
    for do in (5, 15, 20, 30, 60):
        di, m = image(f, do)
        kind = "real" if di > 0 else "virtual"
        print(f"do={do:5.1f}  di={di:7.2f}  m={m:6.2f}  ({kind}, {'inverted' if m < 0 else 'upright'})")
