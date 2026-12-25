"""Width, height and aspect ratio of turtle drawings per generation (90-degree systems)."""
from expand import expand

SYSTEMS = {
    "koch": ("F", {"F": "F+F-F-F+F"}, 90),
    "dragon": ("FX", {"X": "X+YF+", "Y": "-FX-Y"}, 90),
    "hilbert": ("A", {"A": "-BF+AFA+FB-", "B": "+AF-BFB-FA+"}, 90),
}
DIRS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


def extent(s: str) -> tuple[int, int, int]:
    """(width, height, steps) of the lattice path drawn by F's with +/- quarter turns."""
    x = y = h = steps = 0
    xs, ys = [0], [0]
    for c in s:
        if c == "F":
            dx, dy = DIRS[h]
            x, y, steps = x + dx, y + dy, steps + 1
            xs.append(x)
            ys.append(y)
        elif c == "+":
            h = (h + 1) % 4
        elif c == "-":
            h = (h - 1) % 4
    return max(xs) - min(xs), max(ys) - min(ys), steps


def main() -> None:
    for name, (axiom, rules, _) in SYSTEMS.items():
        print(f"== {name} ==")
        for g in range(1, 8):
            w, h, n = extent(expand(axiom, rules, g))
            ratio = w / h if h else float("inf")
            print(f"gen {g}: {w:>4} x {h:<4} steps {n:>6} ratio {ratio:.3f}")


if __name__ == "__main__":
    main()
