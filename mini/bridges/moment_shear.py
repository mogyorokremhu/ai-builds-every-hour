"""Shear force and bending moment diagram (text) for a simply supported beam with a uniform load."""
from __future__ import annotations


def reactions(w: float, length: float) -> tuple[float, float]:
    """Support reactions (N) for a uniform load w (N/m) over the full span."""
    r = w * length / 2
    return r, r


def shear(w: float, length: float, x: float) -> float:
    """Shear force V(x) = R - w x."""
    return reactions(w, length)[0] - w * x


def moment(w: float, length: float, x: float) -> float:
    """Bending moment M(x) = R x - w x^2 / 2."""
    return reactions(w, length)[0] * x - w * x * x / 2


if __name__ == "__main__":
    w, L = 2000.0, 6.0
    print(f"w={w} N/m, L={L} m; max moment wL^2/8 = {w * L * L / 8:.0f} N*m")
    for k in range(0, 13):
        x = L * k / 12
        m = moment(w, L, x)
        print(f"x={x:4.2f}  V={shear(w, L, x):8.1f}  M={m:8.1f}  " + "#" * int(m / 200))
