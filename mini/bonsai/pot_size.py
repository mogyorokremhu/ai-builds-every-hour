"""Suggest a bonsai pot size: depth about equal to trunk thickness, length about 2/3 of tree height."""
import sys


def pot_for(height_cm: float, trunk_mm: float) -> dict:
    return {"length_cm": round(height_cm * 2 / 3, 1), "depth_cm": round(trunk_mm / 10, 1), "width_cm": round(height_cm / 2, 1)}


if __name__ == "__main__":
    h = float(sys.argv[1]) if len(sys.argv) > 1 else 30.0
    t = float(sys.argv[2]) if len(sys.argv) > 2 else 25.0
    p = pot_for(h, t)
    print(f"tree {h} cm, trunk {t} mm -> pot {p['length_cm']} x {p['width_cm']} cm, {p['depth_cm']} cm deep")
