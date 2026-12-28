"""Plateau's rule: three soap films meet at 120 degrees; four edges at the tetrahedral angle."""
import math


def plateau_film_angle() -> float:
    return 120.0


def tetrahedral_angle() -> float:
    """Angle between edges meeting at a four-way vertex, in degrees."""
    return math.degrees(math.acos(-1 / 3))


def foam_vertex_check(angles) -> bool:
    """True if three film angles sum to 360 and each is within 1 degree of 120."""
    return abs(sum(angles) - 360) < 1e-6 and all(abs(a - 120) < 1 for a in angles)


if __name__ == "__main__":
    print(f"film junction: {plateau_film_angle():.0f} deg, vertex: {tetrahedral_angle():.2f} deg")
    assert foam_vertex_check([120, 120, 120]) and not foam_vertex_check([100, 130, 130])
