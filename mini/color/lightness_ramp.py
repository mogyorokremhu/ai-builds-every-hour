"""Generate a perceptual-ish lightness ramp of one hue by stepping HSL lightness.

Usage: python lightness_ramp.py [hue 0-360] [steps]
"""
import colorsys
import sys


def ramp(hue: float, steps: int, sat: float = 0.7) -> list[str]:
    out = []
    for i in range(steps):
        light = 0.08 + 0.84 * i / max(1, steps - 1)
        r, g, b = colorsys.hls_to_rgb(hue / 360, light, sat)
        out.append("#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255)))
    return out


def main() -> None:
    hue = float(sys.argv[1]) if len(sys.argv) > 1 else 210
    steps = int(sys.argv[2]) if len(sys.argv) > 2 else 9
    for c in ramp(hue, steps):
        r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
        print(f"{c}  \x1b[48;2;{r};{g};{b}m        \x1b[0m")


if __name__ == "__main__":
    main()
