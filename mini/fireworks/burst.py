"""Spherical star burst: evenly spread star velocities (Fibonacci sphere) and ASCII projection."""
import math


def sphere_points(n: int) -> list[tuple[float, float, float]]:
    ga = math.pi * (3 - math.sqrt(5))
    pts = []
    for i in range(n):
        z = 1 - 2 * (i + 0.5) / n
        r = math.sqrt(1 - z * z)
        pts.append((r * math.cos(ga * i), r * math.sin(ga * i), z))
    return pts


def render(n: int = 60, size: int = 21, t: float = 1.0) -> str:
    grid = [[" "] * (size * 2) for _ in range(size)]
    for x, y, z in sphere_points(n):
        cx = int(size + x * t * (size - 1))
        cy = int(size // 2 + y * t * (size // 2 - 1))
        if 0 <= cy < size and 0 <= cx < size * 2:
            grid[cy][cx] = "*" if z > 0 else "."
    return "\n".join("".join(r).rstrip() for r in grid)


if __name__ == "__main__":
    pts = sphere_points(200)
    assert all(abs(math.sqrt(x * x + y * y + z * z) - 1) < 1e-9 for x, y, z in pts)
    assert abs(sum(p[2] for p in pts)) < 1e-9  # balanced about the equator
    print(render())
