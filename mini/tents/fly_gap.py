"""Gap between inner tent and fly needed to avoid touching under snow-free wind sag."""
import math


def min_gap_cm(span_m: float, sag_pct: float = 2.0, margin_cm: float = 3.0) -> float:
    """Fly sag is sag_pct of the span; add a margin."""
    return span_m * 100 * sag_pct / 100 + margin_cm


def sag_from_tension(span_m: float, load_n_per_m: float, tension_n: float) -> float:
    """Parabolic cable sag (m) = w L^2 / (8 T)."""
    return load_n_per_m * span_m ** 2 / (8 * tension_n)


if __name__ == "__main__":
    for s in (1.5, 2.2, 3.0):
        print(f"span {s} m -> gap {min_gap_cm(s):.1f} cm, cable sag {sag_from_tension(s, 20, 300) * 100:.1f} cm")
    print(math.isclose(min_gap_cm(2.0), 7.0))
