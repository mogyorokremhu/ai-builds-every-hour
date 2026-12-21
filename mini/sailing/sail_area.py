"""Sail area from triangle dimensions: main, jib and a simple sail-area/displacement ratio."""
import sys


def triangle(base_m: float, height_m: float) -> float:
    """Area of a triangular sail in square metres."""
    return 0.5 * base_m * height_m


def sa_disp(sail_m2: float, displacement_kg: float) -> float:
    """Sail area / displacement ratio (higher = more powerful)."""
    sail_ft2 = sail_m2 * 10.7639
    disp_ft3 = displacement_kg / 1025 * 35.3147  # seawater
    return sail_ft2 / disp_ft3 ** (2 / 3)


def main() -> None:
    main_a = triangle(3.5, 11.0)
    jib_a = triangle(4.2, 10.0)
    total = main_a + jib_a
    disp = float(sys.argv[1]) if len(sys.argv) > 1 else 6500
    print(f"main {main_a:.1f} m2, jib {jib_a:.1f} m2, total {total:.1f} m2")
    print(f"SA/D at {disp:g} kg: {sa_disp(total, disp):.1f}")


if __name__ == "__main__":
    main()
