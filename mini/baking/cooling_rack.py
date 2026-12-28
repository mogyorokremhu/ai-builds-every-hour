"""Cooling rack: how long to wait before slicing so the crumb sets."""
import sys


def wait_minutes(weight_g: float, enriched: bool = False) -> int:
    """Rule of thumb: ~1 hour per 500 g, less for flatbreads, more for enriched doughs."""
    m = weight_g / 500 * 60
    return round(m * (1.25 if enriched else 1.0))


if __name__ == "__main__":
    w = float(sys.argv[1]) if len(sys.argv) > 1 else 900
    print(f"wait {wait_minutes(w)} min (enriched: {wait_minutes(w, True)} min)")
