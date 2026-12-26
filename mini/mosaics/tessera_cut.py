"""How many cubic tesserae (side s) can be cut from a slab of marble, and the waste."""


def pieces(slab_w: float, slab_h: float, side: float, kerf: float = 0.2) -> tuple[int, float]:
    """Return (count, waste fraction) when cutting squares of ``side`` with a saw kerf."""
    step = side + kerf
    n = int((slab_w + kerf) // step) * int((slab_h + kerf) // step)
    return n, 1 - n * side * side / (slab_w * slab_h)


if __name__ == "__main__":
    n, w = pieces(60, 30, 1.0)
    print(f"{n} tesserae, waste {w:.1%}")
