"""ASCII plot of two-source wave interference intensity."""
import math

W, H = 70, 26
SHADES = " .:-=+*#%@"


def intensity(x, y, sources, wavelength=6.0):
    k = 2 * math.pi / wavelength
    re = sum(math.cos(k * math.hypot(x - sx, y - sy)) for sx, sy in sources)
    im = sum(math.sin(k * math.hypot(x - sx, y - sy)) for sx, sy in sources)
    return (re * re + im * im) / (len(sources) ** 2)


if __name__ == "__main__":
    sources = [(W / 2 - 6, H), (W / 2 + 6, H)]
    for row in range(H):
        line = ""
        for col in range(W):
            v = intensity(col, row * 2, sources)
            line += SHADES[min(len(SHADES) - 1, int(v * len(SHADES)))]
        print(line)
