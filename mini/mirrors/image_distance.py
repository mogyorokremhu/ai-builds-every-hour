"""Thin-mirror equation: image distance, magnification and image type.

Usage: python image_distance.py
"""
from __future__ import annotations


def mirror_image(f: float, d_o: float) -> tuple[float, float]:
    """Return (image distance, magnification) for focal length f (concave > 0)."""
    if d_o == f:
        raise ValueError("object at focal point: image at infinity")
    d_i = 1 / (1 / f - 1 / d_o)
    return d_i, -d_i / d_o


def describe(f: float, d_o: float) -> str:
    d_i, m = mirror_image(f, d_o)
    kind = "real" if d_i > 0 else "virtual"
    orient = "inverted" if m < 0 else "upright"
    size = "enlarged" if abs(m) > 1 else "reduced" if abs(m) < 1 else "same size"
    return f"d_o={d_o:5.1f} -> d_i={d_i:7.2f}, m={m:6.2f}: {kind}, {orient}, {size}"


if __name__ == "__main__":
    for label, f in (("concave f=10", 10.0), ("convex f=-10", -10.0)):
        print(label)
        for d in (5, 15, 20, 40):
            print("  " + describe(f, d))
