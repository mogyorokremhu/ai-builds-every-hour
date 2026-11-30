"""Approximate blackbody colour temperature (Kelvin) to RGB (Tanner Helland fit).

Usage: python kelvin_to_rgb.py [kelvin ...]
"""
import math
import sys


def kelvin_to_rgb(k: float) -> tuple[int, int, int]:
    t = max(1000.0, min(40000.0, k)) / 100
    r = 255 if t <= 66 else 329.698727446 * (t - 60) ** -0.1332047592
    if t <= 66:
        g = 99.4708025861 * math.log(t) - 161.1195681661
    else:
        g = 288.1221695283 * (t - 60) ** -0.0755148492
    if t >= 66:
        b = 255
    elif t <= 19:
        b = 0
    else:
        b = 138.5177312231 * math.log(t - 10) - 305.0447927307
    clamp = lambda v: max(0, min(255, round(v)))
    return clamp(r), clamp(g), clamp(b)


def main() -> None:
    ks = [float(a) for a in sys.argv[1:]] or [1900, 2700, 4000, 5500, 6500, 9000]
    for k in ks:
        r, g, b = kelvin_to_rgb(k)
        print(f"{k:7.0f} K  #{r:02x}{g:02x}{b:02x}  \x1b[48;2;{r};{g};{b}m    \x1b[0m")


if __name__ == "__main__":
    main()
