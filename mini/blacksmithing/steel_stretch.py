"""Length gained when drawing out a bar to a smaller cross-section (volume is conserved)."""
import math


def drawn_length(length: float, d_start: float, d_end: float) -> float:
    """New length of a round bar drawn from d_start to d_end diameter."""
    return length * (d_start / d_end) ** 2


def reduction_ratio(d_start: float, d_end: float) -> float:
    """Forging reduction ratio (area before / area after)."""
    return (d_start / d_end) ** 2


def bar_volume_cm3(length_cm: float, d_cm: float) -> float:
    return math.pi * (d_cm / 2) ** 2 * length_cm


if __name__ == "__main__":
    for d in (20, 14, 10):
        print(f"20 mm x 100 mm bar drawn to {d} mm: {drawn_length(100, 20, d):.0f} mm long, ratio {reduction_ratio(20, d):.1f}:1")
