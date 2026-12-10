"""Species-area relationship S = c * A^z: fit z from data and predict habitat-loss extinctions."""
import math

DATA = [(1, 4), (10, 8), (100, 17), (1000, 33), (10000, 70)]  # (area km2, species)


def fit(data=DATA):
    xs = [math.log10(a) for a, _ in data]
    ys = [math.log10(s) for _, s in data]
    n = len(data)
    mx, my = sum(xs) / n, sum(ys) / n
    z = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return 10 ** (my - z * mx), z


def lost_fraction(area_kept: float, z: float) -> float:
    return 1 - area_kept ** z


if __name__ == "__main__":
    c, z = fit()
    print(f"S = {c:.2f} * A^{z:.3f}")
    for kept in (0.9, 0.5, 0.1):
        print(f"keep {kept:.0%} of habitat -> eventually lose {lost_fraction(kept, z):.1%} of species")
