"""Ridgeline length for a hammock: the classic 83% rule. Run: python ridge_line.py [hammock_length_m]."""
import sys


def ridge_line(length_m: float, ratio: float = 0.83) -> float:
    """Structural ridgeline (m) that keeps a comfortable ~30 degree sag."""
    return length_m * ratio


def with_sag_ratio(length_m: float, ratios=(0.75, 0.83, 0.9)) -> list[tuple[float, float]]:
    return [(r, ridge_line(length_m, r)) for r in ratios]


if __name__ == "__main__":
    n = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
    for r, v in with_sag_ratio(n):
        print(f"ratio {r:.2f}: ridgeline {v:.2f} m")
