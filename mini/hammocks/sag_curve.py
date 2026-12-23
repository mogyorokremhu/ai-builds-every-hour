"""ASCII plot of a hammock's catenary-ish sag between two anchors. Run: python sag_curve.py."""
import math


def sag_profile(width: int = 41, depth: int = 8) -> list[int]:
    """Depth (rows) below the anchor line for each column (parabola)."""
    mid = (width - 1) / 2
    return [round(depth * (1 - ((x - mid) / mid) ** 2)) for x in range(width)]


if __name__ == "__main__":
    prof = sag_profile()
    for row in range(max(prof) + 1):
        print("".join("~" if p == row else " " for p in prof).rstrip())
    print("T" + " " * (len(prof) - 2) + "T")
