"""Weft yarn per pick and total weft for a woven piece.

Usage: python weft_per_pick.py [width_cm] [length_cm] [picks_per_cm] [draw_in_pct]
"""
import sys


def weft_total(width_cm: float, length_cm: float, picks_per_cm: float, draw_in_pct: float = 8.0) -> tuple[float, float]:
    """Return (cm of weft per pick, total metres of weft)."""
    per_pick = width_cm * (1 + draw_in_pct / 100)  # weft travels a little more than the width
    picks = length_cm * picks_per_cm
    return per_pick, per_pick * picks / 100


if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:]] + [50, 200, 12, 8][len(sys.argv) - 1:]
    p, t = weft_total(*a[:4])
    print(f"{p:.1f} cm per pick, {t:.1f} m of weft in total")
