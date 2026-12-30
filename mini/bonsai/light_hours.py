"""Daily light needed by bonsai type and a simple shade check for a window position."""
import sys

NEED = {"juniper": 6, "pine": 6, "maple": 4, "ficus": 5, "azalea": 3}  # hours of direct sun


def shortfall(species: str, hours_available: float) -> float:
    return max(0.0, NEED[species] - hours_available)


def verdict(species: str, hours_available: float) -> str:
    s = shortfall(species, hours_available)
    return "fine" if s == 0 else f"short by {s:.1f} h: add a grow light or move outdoors"


if __name__ == "__main__":
    sp = sys.argv[1] if len(sys.argv) > 1 else "juniper"
    h = float(sys.argv[2]) if len(sys.argv) > 2 else 3.5
    print(sp, h, "h ->", verdict(sp, h))
