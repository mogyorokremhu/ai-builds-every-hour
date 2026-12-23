"""Wick picker: suggest a wick size from candle diameter. Run: python wick_size.py [diameter_cm]."""
import sys

# (max diameter in cm, wick label)
WICKS = [(2.5, "CD 4"), (4.0, "CD 8"), (5.5, "CD 12"), (7.0, "CD 18"), (9.0, "CD 24")]


def pick_wick(diameter_cm: float) -> str:
    """Return the smallest listed wick that suits the diameter."""
    if diameter_cm <= 0:
        raise ValueError("diameter must be positive")
    for limit, label in WICKS:
        if diameter_cm <= limit:
            return label
    return "multi-wick (" + str(int(diameter_cm // 7 + 1)) + " x CD 24)"


if __name__ == "__main__":
    d = float(sys.argv[1]) if len(sys.argv) > 1 else 6.0
    print(f"{d} cm candle -> {pick_wick(d)}")
