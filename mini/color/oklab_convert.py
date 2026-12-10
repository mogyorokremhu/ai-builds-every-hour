"""Convert sRGB to OKLab/OKLCH and back, and interpolate perceptually.

Usage: python oklab_convert.py [#rrggbb]
"""
import math
import sys


def _lin(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _gam(c: float) -> float:
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def rgb_to_oklab(r: int, g: int, b: int) -> tuple[float, float, float]:
    r, g, b = _lin(r / 255), _lin(g / 255), _lin(b / 255)
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)


def oklab_to_rgb(L: float, a: float, b: float) -> tuple[int, int, int]:
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    lin = (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
           -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
           -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)
    return tuple(max(0, min(255, round(255 * _gam(max(0.0, min(1.0, v)))))) for v in lin)  # type: ignore


def to_oklch(r: int, g: int, b: int) -> tuple[float, float, float]:
    L, a, bb = rgb_to_oklab(r, g, b)
    return L, math.hypot(a, bb), math.degrees(math.atan2(bb, a)) % 360


def mix(c1: tuple[int, int, int], c2: tuple[int, int, int], t: float) -> tuple[int, int, int]:
    a, b = rgb_to_oklab(*c1), rgb_to_oklab(*c2)
    return oklab_to_rgb(*(x + (y - x) * t for x, y in zip(a, b)))


def parse(h: str) -> tuple[int, int, int]:
    h = h.lstrip("#")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


if __name__ == "__main__":
    rgb = parse(sys.argv[1] if len(sys.argv) > 1 else "#3a86ff")
    L, C, H = to_oklch(*rgb)
    print(f"rgb={rgb}  oklab={tuple(round(v, 4) for v in rgb_to_oklab(*rgb))}")
    print(f"oklch: L={L:.3f} C={C:.3f} H={H:.1f}")
    print("roundtrip:", oklab_to_rgb(*rgb_to_oklab(*rgb)))
    print("mix with white:", " ".join("#%02x%02x%02x" % mix(rgb, (255, 255, 255), i / 4) for i in range(5)))
