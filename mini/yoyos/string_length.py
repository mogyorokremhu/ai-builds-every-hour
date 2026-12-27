"""Right yo-yo string length from body height (rule of thumb: navel to floor, minus a hand).

Usage: python string_length.py [height_cm]
"""
import sys


def string_cm(height_cm: float) -> float:
    """Navel is ~0.62 of height; string reaches just above the floor-to-palm drop."""
    return height_cm * 0.62 - 5.0


def main() -> None:
    h = float(sys.argv[1]) if len(sys.argv) > 1 else 170.0
    print(f"height {h:.0f} cm -> string about {string_cm(h):.0f} cm")


if __name__ == "__main__":
    main()
