"""Place sewing stations evenly along a spine, with kettle stitches at the ends."""
import sys


def stations(spine_height_mm: float, count: int = 4, kettle_mm: float = 15.0):
    usable = spine_height_mm - 2 * kettle_mm
    step = usable / (count - 1) if count > 1 else 0
    return [round(kettle_mm + i * step, 1) for i in range(count)]


if __name__ == "__main__":
    h = float(sys.argv[1]) if len(sys.argv) > 1 else 210
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    print("kettle at 0 and", h, "mm; stations at:", stations(h, n))
