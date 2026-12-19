"""Elastomeric bearing pad check: bearing stress, shape factor and shear deflection limit."""
from __future__ import annotations


def shape_factor(length: float, width: float, layer: float) -> float:
    """S = plan area / (perimeter x layer thickness)."""
    return length * width / (2 * (length + width) * layer)


def bearing_stress(load_kn: float, length_mm: float, width_mm: float) -> float:
    """Average compressive stress in MPa."""
    return load_kn * 1000 / (length_mm * width_mm)


def shear_limit(total_rubber_mm: float) -> float:
    """Allowable horizontal movement: half the rubber thickness (50 % shear strain)."""
    return 0.5 * total_rubber_mm


def check(load_kn: float, length_mm: float, width_mm: float, layer_mm: float, layers: int, movement_mm: float) -> dict:
    s = shape_factor(length_mm, width_mm, layer_mm)
    return {
        "S": round(s, 2),
        "stress_MPa": round(bearing_stress(load_kn, length_mm, width_mm), 2),
        "stress_ok": bearing_stress(load_kn, length_mm, width_mm) <= 11.0,
        "shear_ok": movement_mm <= shear_limit(layer_mm * layers),
    }


if __name__ == "__main__":
    print(check(900, 400, 300, 12, 4, 20))
    print(check(1500, 400, 300, 12, 4, 30))
