"""Lace pattern repeat: how many motif repeats fit a width, and the leftover to adjust."""
import sys


def repeats(width_cm: float, motif_cm: float) -> tuple[int, float]:
    """Whole repeats that fit and the leftover width."""
    if motif_cm <= 0 or width_cm < 0:
        raise ValueError("motif must be positive and width non-negative")
    n = int(width_cm // motif_cm)
    return n, round(width_cm - n * motif_cm, 4)


def stretch_to_fit(width_cm: float, motif_cm: float) -> float:
    """Scale factor for the motif so a whole number of repeats fills the width exactly."""
    n, _ = repeats(width_cm, motif_cm)
    n = max(n, 1)
    return width_cm / (n * motif_cm)


if __name__ == "__main__":
    w, m = float(sys.argv[1]) if len(sys.argv) > 1 else 100.0, float(sys.argv[2]) if len(sys.argv) > 2 else 7.5
    print(repeats(w, m), round(stretch_to_fit(w, m), 4))
