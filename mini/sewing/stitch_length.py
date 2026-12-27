"""Stitch count and thread use for a seam.

Usage: python stitch_length.py [seam_cm] [stitches_per_cm]
Machine seams need roughly 3x the seam length in thread (lockstitch, medium fabric).
"""
import sys


def stitches(seam_cm: float, per_cm: float) -> int:
    return round(seam_cm * per_cm)


def thread_cm(seam_cm: float, factor: float = 3.0) -> float:
    return seam_cm * factor


if __name__ == "__main__":
    seam = float(sys.argv[1]) if len(sys.argv) > 1 else 120.0
    per = float(sys.argv[2]) if len(sys.argv) > 2 else 4.0
    print(f"{seam:.0f} cm seam at {per:g} stitches/cm: {stitches(seam, per)} stitches")
    print(f"thread needed: about {thread_cm(seam) / 100:.2f} m")
