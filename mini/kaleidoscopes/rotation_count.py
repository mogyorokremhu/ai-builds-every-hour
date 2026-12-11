"""How many distinct images does a kaleidoscope with two mirrors at angle 180/n degrees give?"""


def images(angle_deg: float) -> int:
    """Number of images (including the object) formed by two mirrors at the given angle."""
    n = 360 / angle_deg
    if abs(n - round(n)) > 1e-9:
        raise ValueError("360/angle must be an integer for a clean pattern")
    return round(n)


def sector_pattern(angle_deg: float) -> list[int]:
    """Orientation (0 = normal, 1 = mirrored) of each sector around the centre."""
    n = images(angle_deg)
    return [k % 2 for k in range(n)]


if __name__ == "__main__":
    for a in (90, 60, 45, 36, 30):
        print(f"{a:>3} deg -> {images(a)} images, pattern {sector_pattern(a)}")
    assert images(60) == 6 and images(45) == 8
    assert sector_pattern(90) == [0, 1, 0, 1]
    try:
        images(50)
    except ValueError:
        print("50 deg correctly rejected")
