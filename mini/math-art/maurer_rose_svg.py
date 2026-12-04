"""Maurer rose: connect points of a rose curve r=sin(n*t) at fixed angle steps; writes SVG."""
import math


def maurer(n: int = 6, d: int = 71, size: int = 400) -> str:
    pts = []
    for k in range(361):
        t = math.radians(k * d)
        r = math.sin(n * t)
        pts.append((size / 2 + size * 0.45 * r * math.cos(t), size / 2 + size * 0.45 * r * math.sin(t)))
    path = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}">'
            f'<rect width="100%" height="100%" fill="black"/>'
            f'<polyline points="{path}" fill="none" stroke="hotpink" stroke-width="0.6"/></svg>')


if __name__ == "__main__":
    with open("maurer_rose.svg", "w") as f:
        f.write(maurer())
    print("wrote maurer_rose.svg")
