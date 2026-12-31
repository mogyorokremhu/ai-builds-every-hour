"""Turns of string on the axle for a given string length, and how full the gap gets.

Usage: python wind_turns.py [string_len_m] [string_dia_mm] [gap_width_mm]
"""
import sys


def wraps_per_layer(gap_mm: float, string_dia_mm: float) -> int:
    return max(1, int(gap_mm // string_dia_mm))


def layers_needed(length_m: float, axle_r_mm: float, dia_mm: float, gap_mm: float) -> int:
    """Layers stacked on the axle, each layer's radius growing by one string diameter."""
    per = wraps_per_layer(gap_mm, dia_mm)
    left, layers, r = length_m * 1000, 0, axle_r_mm
    while left > 0:
        left -= per * 2 * 3.141592653589793 * (r + dia_mm / 2)
        r += dia_mm
        layers += 1
    return layers


def main() -> None:
    a = [float(x) for x in sys.argv[1:]]
    length, dia, gap = (a + [0.8, 1.2, 4.5][len(a):])[:3]
    print(f"{wraps_per_layer(gap, dia)} wraps/layer, {layers_needed(length, 3.0, dia, gap)} layers")


if __name__ == "__main__":
    main()
