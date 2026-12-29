"""Atomic packing fraction of simple cubic, BCC, FCC and diamond lattices."""
import math

LATTICES = {
    "simple cubic": (1, 2.0, 1.0),                 # atoms/cell, nearest-neighbour dist in units of a, ...
    "BCC": (2, math.sqrt(3) / 2, 1.0),
    "FCC": (4, math.sqrt(2) / 2, 1.0),
    "diamond": (8, math.sqrt(3) / 4, 1.0),
}


def fraction(atoms: int, nn: float) -> float:
    """Touching spheres have radius nn/2 (cell edge a = 1)."""
    r = nn / 2
    return atoms * 4 / 3 * math.pi * r ** 3


if __name__ == "__main__":
    for name, (n, nn, _) in LATTICES.items():
        nn = 1.0 if name == "simple cubic" else nn
        print(f"{name:13s} {fraction(n, nn):.4f}")
