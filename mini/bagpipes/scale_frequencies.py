"""Great Highland bagpipe chanter scale: just-intonation frequencies from a low-A reference."""
import sys

# Ratios relative to low G (the chanter's lowest note), just intonation.
NOTES = [("Low G", 1 / 1), ("Low A", 9 / 8), ("B", 5 / 4), ("C#", 4 / 3), ("D", 3 / 2),
         ("E", 5 / 3), ("F#", 15 / 8), ("High G", 2 / 1), ("High A", 9 / 4)]


def scale(low_a_hz: float = 480.0) -> list[tuple[str, float]]:
    """Return (name, Hz) pairs with Low A tuned to ``low_a_hz``."""
    low_g = low_a_hz / (9 / 8)
    return [(n, low_g * r) for n, r in NOTES]


def main() -> None:
    a = float(sys.argv[1]) if len(sys.argv) > 1 else 480.0
    for name, hz in scale(a):
        print(f"{name:7} {hz:8.2f} Hz")


if __name__ == "__main__":
    main()
