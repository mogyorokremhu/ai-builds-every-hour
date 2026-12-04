"""Convert between RGB and HSV (hue 0-360, saturation/value 0-1).

Usage: python hsv_convert.py [#rrggbb]
"""
import colorsys
import sys


def rgb_to_hsv(r: int, g: int, b: int) -> tuple[float, float, float]:
    mx, mn = max(r, g, b) / 255, min(r, g, b) / 255
    rr, gg, bb = r / 255, g / 255, b / 255
    d = mx - mn
    if d == 0:
        h = 0.0
    elif mx == rr:
        h = 60 * (((gg - bb) / d) % 6)
    elif mx == gg:
        h = 60 * ((bb - rr) / d + 2)
    else:
        h = 60 * ((rr - gg) / d + 4)
    return h, (0.0 if mx == 0 else d / mx), mx


def hsv_to_rgb(h: float, s: float, v: float) -> tuple[int, int, int]:
    c = v * s
    x = c * (1 - abs((h / 60) % 2 - 1))
    m = v - c
    sector = int(h % 360 // 60)
    rr, gg, bb = [(c, x, 0), (x, c, 0), (0, c, x), (0, x, c), (x, 0, c), (c, 0, x)][sector]
    return round((rr + m) * 255), round((gg + m) * 255), round((bb + m) * 255)


if __name__ == "__main__":
    for rgb in [(255, 0, 0), (12, 200, 99), (128, 128, 128), (250, 3, 180)]:
        h, s, v = rgb_to_hsv(*rgb)
        ch, cs, cv = colorsys.rgb_to_hsv(*(c / 255 for c in rgb))
        assert abs(h / 360 - ch) < 1e-9 and abs(s - cs) < 1e-9 and abs(v - cv) < 1e-9
        assert hsv_to_rgb(h, s, v) == rgb
    hx = (sys.argv[1] if len(sys.argv) > 1 else "#ff7f50").lstrip("#")
    rgb = tuple(int(hx[i:i + 2], 16) for i in (0, 2, 4))
    h, s, v = rgb_to_hsv(*rgb)
    print(f"RGB {rgb} -> HSV h={h:.1f} s={s:.3f} v={v:.3f}")
