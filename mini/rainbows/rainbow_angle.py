"""Primary-rainbow angles: where each colour sits, measured from the antisolar point."""
import math


def rainbow_angle(n: float, k: int = 1) -> float:
    """Deviation-based angle (degrees from antisolar point) for refractive index n, k internal reflections."""
    best = None
    for i in range(1, 9000):
        a = math.radians(i / 100)
        r = math.asin(math.sin(a) / n)
        dev = math.degrees(2 * (a - r) + k * (math.pi - 2 * r) + 0 * a)
        best = dev if best is None or dev < best else best
    return 180 - best if k == 1 else best - 180


if __name__ == "__main__":
    for name, n in (("red", 1.331), ("green", 1.335), ("violet", 1.344)):
        print(f"{name:7s} n={n}: {rainbow_angle(n):.1f} deg")
