"""Gielis superformula: one polar equation that morphs between stars, flowers and polygons.
python ascii_superformula.py"""
import math

SHAPES = [(6, 1, 1, 1), (5, 2, 7, 7), (8, 0.5, 0.5, 8)]  # m, n1, n2, n3


def radius(phi: float, m: float, n1: float, n2: float, n3: float) -> float:
    t1 = abs(math.cos(m * phi / 4)) ** n2
    t2 = abs(math.sin(m * phi / 4)) ** n3
    return (t1 + t2) ** (-1 / n1)


def draw(m: float, n1: float, n2: float, n3: float, w: int = 40, h: int = 20) -> list[str]:
    grid = [[" "] * w for _ in range(h)]
    pts = []
    for i in range(1500):
        phi = i / 1500 * 2 * math.pi
        r = radius(phi, m, n1, n2, n3)
        pts.append((r * math.cos(phi), r * math.sin(phi)))
    big = max(max(abs(x), abs(y)) for x, y in pts) or 1
    for x, y in pts:
        cx = int(w / 2 + x / big * (w / 2 - 1))
        cy = int(h / 2 - y / big * (h / 2 - 1))
        grid[cy][cx] = "#"
    return ["".join(r).rstrip() for r in grid]


def main() -> None:
    for params in SHAPES:
        print(f"m={params[0]} n1={params[1]} n2={params[2]} n3={params[3]}")
        print("\n".join(draw(*params)))
        print()


if __name__ == "__main__":
    main()
