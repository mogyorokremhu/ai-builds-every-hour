"""Plan the shortest control order for a small orienteering course (brute-force TSP)."""
import itertools
import math

CONTROLS = {"S": (0, 0), "A": (120, 300), "B": (400, 150), "C": (250, 520), "D": (520, 480), "F": (600, 50)}


def dist(a, b):
    return math.dist(CONTROLS[a], CONTROLS[b])


def length(order):
    path = ["S", *order, "F"]
    return sum(dist(p, q) for p, q in zip(path, path[1:]))


def best_order():
    mids = [c for c in CONTROLS if c not in "SF"]
    return min(itertools.permutations(mids), key=length)


if __name__ == "__main__":
    o = best_order()
    print("S ->", " -> ".join(o), "-> F", f"({length(o):.0f} m)")
