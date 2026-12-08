"""Compute endpaper cut size from book block dimensions (with grain and trim allowance)."""
import sys


def endpaper_size(height_mm: float, width_mm: float, trim: float = 5.0, folded: bool = True):
    """Return (height, width) to cut; a folded endpaper is twice the page width plus trim."""
    w = width_mm * (2 if folded else 1) + trim
    return round(height_mm + trim, 1), round(w, 1)


if __name__ == "__main__":
    h = float(sys.argv[1]) if len(sys.argv) > 1 else 210
    w = float(sys.argv[2]) if len(sys.argv) > 2 else 148
    print("cut endpaper (h x w mm):", endpaper_size(h, w))
