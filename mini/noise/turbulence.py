"""Turbulence and ridged noise from Perlin octaves, shown as marble/cloud ASCII (imports perlin.py).
Usage: python turbulence.py [seed]"""
import math
import sys

from perlin import Perlin

SHADES = " .:-=+*#%@"


def turbulence(pn: Perlin, x: float, y: float, octaves: int = 5) -> float:
    """Sum of |noise| over octaves, normalised to roughly 0..1."""
    total, amp, freq, norm = 0.0, 1.0, 1.0, 0.0
    for _ in range(octaves):
        total += abs(pn.noise(x * freq, y * freq)) * amp
        norm += amp
        amp *= 0.5
        freq *= 2.0
    return total / norm


def ridged(pn: Perlin, x: float, y: float, octaves: int = 5) -> float:
    """Ridge noise: 1 - |noise| squared, giving sharp crests."""
    total, amp, freq, norm = 0.0, 1.0, 1.0, 0.0
    for _ in range(octaves):
        total += (1 - abs(pn.noise(x * freq, y * freq))) ** 2 * amp
        norm += amp
        amp *= 0.5
        freq *= 2.0
    return total / norm


def marble(pn: Perlin, x: float, y: float) -> float:
    """Classic marble: sine stripes perturbed by turbulence, in 0..1."""
    return (math.sin((x + 4 * turbulence(pn, x, y)) * math.pi) + 1) / 2


def shade(v: float) -> str:
    return SHADES[min(int(max(v, 0.0) * len(SHADES)), len(SHADES) - 1)]


def render(fn, pn: Perlin, w: int = 60, h: int = 14) -> str:
    return "\n".join("".join(shade(fn(pn, i * 0.1, j * 0.2)) for i in range(w)) for j in range(h))


if __name__ == "__main__":
    pn = Perlin(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
    for name, fn in (("turbulence", turbulence), ("ridged", ridged), ("marble", marble)):
        print(f"--- {name} ---")
        print(render(fn, pn))
