"""Kaleidoscope symmetry: reflect a wedge of random pixels into a full ASCII disc."""
import math
import random


def wedge_value(x: float, y: float, rng: random.Random, cache: dict) -> str:
    key = (round(x, 1), round(y, 1))
    if key not in cache:
        cache[key] = rng.choice(" .:*#o+")
    return cache[key]


def fold(angle: float, sectors: int) -> float:
    """Fold an angle into the base wedge by mirroring alternate sectors."""
    width = 2 * math.pi / sectors
    a = angle % (2 * math.pi)
    k = int(a // width)
    r = a - k * width
    return width - r if k % 2 else r


def render(size: int = 21, sectors: int = 6, seed: int = 3) -> list[str]:
    rng, cache, rows = random.Random(seed), {}, []
    for j in range(-(size // 2), size // 2 + 1):
        row = ""
        for i in range(-size, size + 1):
            x, y = i / 2, j
            r = math.hypot(x, y)
            if r > size / 2:
                row += " "
                continue
            a = fold(math.atan2(y, x), sectors)
            row += wedge_value(r * math.cos(a), r * math.sin(a), rng, cache)
        rows.append(row)
    return rows


if __name__ == "__main__":
    out = render()
    print("\n".join(out))
    assert len(out) == 21 and len({len(r) for r in out}) == 1
    # mirror symmetry about the horizontal axis (angle 0 is a fold line)
    assert out == out[::-1], "disc must be vertically symmetric"
    print("ok")
