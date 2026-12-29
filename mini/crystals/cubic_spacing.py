"""Interplanar spacing in a cubic crystal: d = a / sqrt(h^2+k^2+l^2). Usage: python cubic_spacing.py [a_A]"""
import math
import sys


def spacing(a: float, h: int, k: int, l: int) -> float:
    return a / math.sqrt(h * h + k * k + l * l)


if __name__ == "__main__":
    a = float(sys.argv[1]) if len(sys.argv) > 1 else 5.64  # NaCl lattice constant
    for hkl in [(1, 0, 0), (1, 1, 0), (1, 1, 1), (2, 0, 0), (2, 2, 0), (3, 1, 1)]:
        print(f"d{hkl} = {spacing(a, *hkl):.3f} A")
