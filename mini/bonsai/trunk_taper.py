"""Check a trunk against the classic bonsai taper rule: base about 1/6 of height, smooth narrowing."""
import sys


def ideal_base(height_cm: float) -> float:
    return height_cm / 6.0


def taper_profile(base_cm: float, height_cm: float, steps: int = 6):
    """Trunk diameter at evenly spaced heights, linear taper to 25% of base at the top."""
    return [(round(height_cm * i / steps, 1), round(base_cm * (1 - 0.75 * i / steps), 2)) for i in range(steps + 1)]


if __name__ == "__main__":
    h = float(sys.argv[1]) if len(sys.argv) > 1 else 36.0
    b = float(sys.argv[2]) if len(sys.argv) > 2 else 5.0
    print(f"height {h} cm: ideal base {ideal_base(h):.1f} cm, yours {b} cm ({b / ideal_base(h) * 100:.0f}% of ideal)")
    for y, d in taper_profile(b, h):
        print(f"{y:5.1f} cm | {'#' * int(d * 6)} {d} cm")
