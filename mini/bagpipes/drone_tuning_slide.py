"""How far a drone tuning slide must move to bring a drone from a flat pitch up to target."""
import math


def cents(f_from: float, f_to: float) -> float:
    return 1200 * math.log2(f_to / f_from)


def slide_travel(cents_flat: float, sounding_length_mm: float = 380.0) -> float:
    """Length change (mm) of the sounding pipe needed to raise pitch by cents_flat (open-pipe model)."""
    return sounding_length_mm * (1 - 2 ** (-cents_flat / 1200))


if __name__ == "__main__":
    target = 480.0
    for f in (470, 474, 477, 479):
        c = cents(f, target)
        print(f"{f} Hz -> {target:.0f} Hz: {c:5.1f} cents sharp needed, pull slide {slide_travel(c):5.2f} mm")
