"""Reefing advisor: suggest a reef count from true wind speed and boat stability class."""
import sys

# (first reef, second reef, third reef) true wind thresholds in knots
CLASSES = {
    "racer": (18, 24, 30),
    "cruiser": (16, 21, 27),
    "heavy": (20, 26, 32),
}


def reefs(wind_kn: float, boat: str = "cruiser") -> int:
    """Number of reefs (0-3) recommended for the given true wind."""
    return sum(wind_kn >= t for t in CLASSES[boat])


def main() -> None:
    wind = float(sys.argv[1]) if len(sys.argv) > 1 else 22
    for boat in CLASSES:
        print(f"{boat:8s} at {wind:g} kn: {reefs(wind, boat)} reef(s)")


if __name__ == "__main__":
    main()
