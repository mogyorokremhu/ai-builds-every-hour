"""Minimum soil temperature to sow directly, with a go/wait verdict.

Usage: python soil_temp_sowing.py [soil_temp_c]
"""
import sys

MIN_SOIL_C = {"peas": 5, "spinach": 5, "lettuce": 7, "carrot": 8, "beans": 15, "squash": 18, "tomato": 16}


def ready(soil_c: float) -> dict[str, bool]:
    """Which crops can be direct-sown at this soil temperature."""
    return {crop: soil_c >= t for crop, t in MIN_SOIL_C.items()}


def main(argv: list[str]) -> None:
    soil = float(argv[0]) if argv else 10.0
    for crop, ok in ready(soil).items():
        print(f"{crop:8s} {'sow now' if ok else f'wait (needs {MIN_SOIL_C[crop]} C)'}")


if __name__ == "__main__":
    main(sys.argv[1:])
