"""Elastic stretch of a yo-yo string under the tension of a hard stop.

Usage: python string_stretch.py [string_len_m] [tension_n] [stiffness_n_per_m_per_m]
"""
import sys


def stretch(length: float, tension: float, k_per_m: float = 900.0) -> float:
    """Extension in metres: a string of length L has stiffness k_per_m / L."""
    return tension * length / k_per_m


def main() -> None:
    a = [float(x) for x in sys.argv[1:]]
    length, tension, k = (a + [1.0, 20.0, 900.0][len(a):])[:3]
    d = stretch(length, tension, k)
    print(f"stretch {d*1000:.1f} mm ({d/length*100:.2f}% of length)")


if __name__ == "__main__":
    main()
