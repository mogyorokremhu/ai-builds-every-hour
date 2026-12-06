"""Beam deflection: max deflection of a simply supported beam under common loads."""
from __future__ import annotations


def point_load_center(load_n: float, length_m: float, e_pa: float, i_m4: float) -> float:
    """Max deflection (m) for a central point load: P L^3 / (48 E I)."""
    return load_n * length_m ** 3 / (48 * e_pa * i_m4)


def uniform_load(w_n_per_m: float, length_m: float, e_pa: float, i_m4: float) -> float:
    """Max deflection (m) for a uniform load: 5 w L^4 / (384 E I)."""
    return 5 * w_n_per_m * length_m ** 4 / (384 * e_pa * i_m4)


def rect_inertia(width_m: float, height_m: float) -> float:
    """Second moment of area of a rectangle: b h^3 / 12."""
    return width_m * height_m ** 3 / 12


if __name__ == "__main__":
    E_STEEL = 200e9
    i = rect_inertia(0.1, 0.2)
    for span in (2, 4, 6, 8):
        p = point_load_center(10_000, span, E_STEEL, i) * 1000
        u = uniform_load(2_000, span, E_STEEL, i) * 1000
        print(f"span {span} m: point {p:7.3f} mm | uniform {u:7.3f} mm")
