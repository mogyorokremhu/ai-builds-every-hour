"""Thin-lens equation: image distance, magnification and image type."""


def image_distance(focal: float, obj: float) -> float:
    """1/f = 1/do + 1/di; returns di (negative means a virtual image)."""
    if obj == focal:
        raise ValueError("object at the focal point: image at infinity")
    return 1 / (1 / focal - 1 / obj)


def magnification(obj: float, img: float) -> float:
    return -img / obj


def main() -> None:
    f = 10.0
    for do in (30.0, 20.0, 15.0, 5.0):
        di = image_distance(f, do)
        m = magnification(do, di)
        kind = "real, inverted" if di > 0 else "virtual, upright"
        print(f"f={f} do={do:5.1f} -> di={di:7.2f} m={m:6.2f} ({kind})")


if __name__ == "__main__":
    main()
