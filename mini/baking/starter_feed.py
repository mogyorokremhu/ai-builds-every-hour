"""Sourdough starter feeding: flour/water/starter amounts for a ratio and total."""
import sys


def feed(total: float, ratio: tuple[int, int, int] = (1, 5, 5)) -> dict:
    """Split `total` grams into starter:water:flour by ratio (e.g. 1:5:5)."""
    s = sum(ratio)
    return {k: round(total * r / s, 1) for k, r in zip(("starter", "water", "flour"), ratio)}


if __name__ == "__main__":
    total = float(sys.argv[1]) if len(sys.argv) > 1 else 200
    for r in ((1, 1, 1), (1, 2, 2), (1, 5, 5), (1, 10, 10)):
        d = feed(total, r)
        print(f"{r[0]}:{r[1]}:{r[2]}  starter {d['starter']}g  water {d['water']}g  flour {d['flour']}g")
