"""Warp length needed: cloth length + take-up + shrinkage + loom waste.

Usage: python warp_length.py [cloth_cm] [takeup_pct] [shrink_pct] [waste_cm]
"""
import sys


def warp_length(cloth_cm: float, takeup_pct: float, shrink_pct: float, waste_cm: float) -> float:
    """Return the warp length in cm to wind on."""
    if not 0 <= shrink_pct < 100:
        raise ValueError("shrinkage must be in [0, 100)")
    woven = cloth_cm / (1 - shrink_pct / 100)  # length on the loom before wet finishing
    return woven * (1 + takeup_pct / 100) + waste_cm


if __name__ == "__main__":
    a = [float(x) for x in sys.argv[1:]] + [200, 10, 12, 60][len(sys.argv) - 1:]
    print(f"Wind {warp_length(*a[:4]):.1f} cm of warp")
