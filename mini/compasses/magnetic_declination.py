"""Convert between magnetic and true bearings given a declination.

Run: python magnetic_declination.py [bearing] [declination]
Declination is positive when magnetic north lies east of true north.
"""
import sys


def magnetic_to_true(magnetic: float, declination: float) -> float:
    return (magnetic + declination) % 360


def true_to_magnetic(true: float, declination: float) -> float:
    return (true - declination) % 360


if __name__ == "__main__":
    bearing = float(sys.argv[1]) if len(sys.argv) > 1 else 90.0
    decl = float(sys.argv[2]) if len(sys.argv) > 2 else 5.0
    print(f"magnetic {bearing:.1f} deg, declination {decl:+.1f} -> true {magnetic_to_true(bearing, decl):.1f} deg")
    print(f"true {bearing:.1f} deg, declination {decl:+.1f} -> magnetic {true_to_magnetic(bearing, decl):.1f} deg")
