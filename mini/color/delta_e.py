"""CIE76 colour difference (Delta E) between two hex colours via CIELAB (D65).

Usage: python delta_e.py [#a] [#b]
"""
import sys


def to_lab(h: str) -> tuple[float, float, float]:
    h = h.lstrip("#")
    rgb = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    r, g, b = lin
    x = (0.4124 * r + 0.3576 * g + 0.1805 * b) / 0.95047
    y = 0.2126 * r + 0.7152 * g + 0.0722 * b
    z = (0.0193 * r + 0.1192 * g + 0.9505 * b) / 1.08883

    def f(t: float) -> float:
        return t ** (1 / 3) if t > 216 / 24389 else (24389 / 27 * t + 16) / 116
    fx, fy, fz = f(x), f(y), f(z)
    return 116 * fy - 16, 500 * (fx - fy), 200 * (fy - fz)


def delta_e(a: str, b: str) -> float:
    la, lb = to_lab(a), to_lab(b)
    return sum((p - q) ** 2 for p, q in zip(la, lb)) ** 0.5


def main() -> None:
    a = sys.argv[1] if len(sys.argv) > 1 else "#ff0000"
    b = sys.argv[2] if len(sys.argv) > 2 else "#ee1111"
    d = delta_e(a, b)
    verdict = "imperceptible" if d < 1 else "barely noticeable" if d < 2.3 else "noticeable" if d < 10 else "clearly different"
    print(f"{a} vs {b}: dE76 = {d:.2f} ({verdict})")


if __name__ == "__main__":
    main()
