"""Two touching bubbles share a wall; the smaller one has higher pressure so the wall bulges into the bigger."""
GAMMA = 0.025


def wall_radius(r1: float, r2: float) -> float:
    """Radius of curvature of the shared film: 1/R = 1/r2 - 1/r1 (r1 > r2 means wall bulges into r1)."""
    if r1 == r2:
        return float("inf")
    return 1 / abs(1 / r2 - 1 / r1)


def merged_radius(r1: float, r2: float) -> float:
    """Radius of one bubble holding the same total surface area (film area conserved, ignoring the wall)."""
    return (r1 ** 2 + r2 ** 2) ** 0.5


if __name__ == "__main__":
    for a, b in ((20, 10), (20, 20), (30, 15)):
        w = wall_radius(a, b)
        print(f"bubbles {a}mm + {b}mm: wall radius {w:.1f}mm, merged radius {merged_radius(a, b):.1f}mm")
