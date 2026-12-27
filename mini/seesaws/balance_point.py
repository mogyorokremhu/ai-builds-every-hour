"""Where must the pivot sit so a seesaw balances?

Usage: python balance_point.py [weight:position ...]   (positions in metres along the plank)
"""
import sys


def balance_point(loads: list[tuple[float, float]]) -> float:
    """Centre of mass of (weight, position) pairs."""
    total = sum(w for w, _ in loads)
    if total <= 0:
        raise ValueError("need positive total weight")
    return sum(w * x for w, x in loads) / total


def main() -> None:
    args = sys.argv[1:] or ["30:0", "20:4"]
    loads = [(float(a.split(":")[0]), float(a.split(":")[1])) for a in args]
    print(f"pivot at {balance_point(loads):.2f} m")


if __name__ == "__main__":
    main()
