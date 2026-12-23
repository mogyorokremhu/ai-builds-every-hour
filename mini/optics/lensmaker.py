"""Lensmaker's equation: focal length from refractive index and surface radii."""
import sys


def focal_length(n: float, r1: float, r2: float, n_medium: float = 1.0) -> float:
    """1/f = (n/n_medium - 1) * (1/R1 - 1/R2); thin lens, radii signed (convex first surface > 0)."""
    power = (n / n_medium - 1) * (1 / r1 - 1 / r2)
    if power == 0:
        raise ValueError("flat lens: infinite focal length")
    return 1 / power


def kind(f: float) -> str:
    return "converging" if f > 0 else "diverging"


if __name__ == "__main__":
    n = float(sys.argv[1]) if len(sys.argv) > 1 else 1.5
    for name, r1, r2 in [("biconvex", 10, -10), ("plano-convex", 10, float("inf")),
                         ("biconcave", -10, 10), ("meniscus", 10, 20)]:
        f = focal_length(n, r1, r2)
        print(f"{name:13s} n={n}: f = {f:8.2f} cm ({kind(f)})")
