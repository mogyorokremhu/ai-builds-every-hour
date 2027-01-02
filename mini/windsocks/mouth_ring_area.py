"""Mouth ring area and the open-area ratio to the tail end."""
import math


def ratio(mouth_d: float, tail_d: float) -> tuple[float, float]:
    """Return (mouth area, mouth/tail area ratio) for diameters in metres."""
    a = math.pi * (mouth_d / 2) ** 2
    b = math.pi * (tail_d / 2) ** 2
    return a, a / b


if __name__ == "__main__":
    a, r = ratio(0.45, 0.15)
    print(f"mouth {a:.3f} m2, ratio {r:.1f}")
