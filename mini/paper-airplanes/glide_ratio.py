"""Glide distance from launch height and lift-to-drag ratio, with a tiny sweep table."""


def glide_distance(height_m: float, lift_to_drag: float) -> float:
    """Horizontal distance covered while descending height_m at a steady glide."""
    return height_m * lift_to_drag


def main() -> None:
    assert glide_distance(2.0, 5) == 10.0
    print("L/D   2m launch   3m launch")
    for ld in (2, 4, 6, 8):
        print(f"{ld:>3}   {glide_distance(2, ld):>7.1f} m   {glide_distance(3, ld):>7.1f} m")


if __name__ == "__main__":
    main()
