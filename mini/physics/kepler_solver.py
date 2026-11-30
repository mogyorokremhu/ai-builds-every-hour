"""Solve Kepler's equation M = E - e sin E (Newton) and print an orbit's positions."""
import math


def solve_kepler(M: float, e: float, tol: float = 1e-12) -> float:
    """Return eccentric anomaly E for mean anomaly M and eccentricity 0 <= e < 1."""
    E = M if e < 0.8 else math.pi
    for _ in range(50):
        d = (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
        E -= d
        if abs(d) < tol:
            break
    return E


def position(M: float, e: float, a: float = 1.0):
    """(x, y) in the orbital plane, focus at the origin."""
    E = solve_kepler(M, e)
    return a * (math.cos(E) - e), a * math.sqrt(1 - e * e) * math.sin(E)


if __name__ == "__main__":
    e = 0.6
    for i in range(0, 13):
        M = 2 * math.pi * i / 12
        x, y = position(M, e)
        r = math.hypot(x, y)
        print(f"M={M:5.2f}  x={x:7.3f} y={y:7.3f}  r={r:5.3f}")
