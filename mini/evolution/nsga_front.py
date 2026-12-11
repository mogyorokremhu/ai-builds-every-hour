"""Pareto front extraction (non-dominated sorting) for two minimised objectives."""
import random

random.seed(9)


def dominates(a, b):
    return all(x <= y for x, y in zip(a, b)) and any(x < y for x, y in zip(a, b))


def fronts(points):
    remaining = list(range(len(points)))
    out = []
    while remaining:
        front = [i for i in remaining
                 if not any(dominates(points[j], points[i]) for j in remaining if j != i)]
        out.append(front)
        remaining = [i for i in remaining if i not in front]
    return out


if __name__ == "__main__":
    pts = [(random.random(), random.random()) for _ in range(40)]
    for n, f in enumerate(fronts(pts)[:4], 1):
        print(f"front {n}: {len(f)} points", sorted(round(pts[i][0], 2) for i in f)[:5], "...")
