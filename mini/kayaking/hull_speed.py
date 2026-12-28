"""Theoretical displacement hull speed of a kayak: 1.34 * sqrt(waterline length in feet) knots."""
import sys

def hull_speed_knots(lwl_m: float) -> float:
    return 1.34 * (lwl_m * 3.28084) ** 0.5

if __name__ == "__main__":
    for arg in sys.argv[1:] or ["4.0", "4.5", "5.2"]:
        l = float(arg)
        k = hull_speed_knots(l)
        print(f"LWL {l:.1f} m -> {k:.2f} kn ({k * 1.852:.2f} km/h)")
