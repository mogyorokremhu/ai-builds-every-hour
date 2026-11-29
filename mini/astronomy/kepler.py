"""Solve Kepler's equation and trace an elliptical orbit (standard library only)."""
import math


def solve_kepler(M: float, e: float, tol: float = 1e-12) -> float:
    """Eccentric anomaly E from mean anomaly M (radians) by Newton iteration."""
    E = M if e < 0.8 else math.pi
    for _ in range(50):
        d = (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
        E -= d
        if abs(d) < tol:
            break
    return E


def position(a: float, e: float, M: float) -> tuple[float, float]:
    """(x, y) in the orbital plane, focus at origin."""
    E = solve_kepler(M, e)
    return a * (math.cos(E) - e), a * math.sqrt(1 - e * e) * math.sin(E)


if __name__ == "__main__":
    e = 0.6
    for k in range(9):
        M = 2 * math.pi * k / 8
        x, y = position(1.0, e, M)
        r = math.hypot(x, y)
        print(f"M={k}/8 orbit  x={x:+.3f} y={y:+.3f} r={r:.3f}")
        E = solve_kepler(M, e)
        assert abs(E - e * math.sin(E) - M) < 1e-9
