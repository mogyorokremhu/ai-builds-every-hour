"""Waveshaping: a pure sine is pushed through tanh and a Chebyshev polynomial to add harmonics. Usage: python waveshaper.py [out.wav]"""
import math
import struct
import sys
import wave

RATE = 22050


def write_wav(path: str, y: list[float]) -> None:
    peak = max(abs(v) for v in y) or 1.0
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(20000 * v / peak)) for v in y))
    print("wrote", path, len(y), "samples")


def soft_clip(x: float, drive: float) -> float:
    return math.tanh(drive * x)


def chebyshev3(x: float) -> float:
    """T3(x) = 4x^3 - 3x: turns a sine at f into a sine at 3f."""
    return 4 * x**3 - 3 * x


def render(freq: float, secs: float) -> list[float]:
    n = int(RATE * secs)
    out = []
    for i in range(n):
        drive = 1 + 9 * i / n  # sweep the distortion up
        env = min(1.0, i / 500) * (1 - i / n) ** 0.3
        x = math.sin(2 * math.pi * freq * i / RATE)
        out.append(env * (0.7 * soft_clip(x, drive) + 0.3 * chebyshev3(x)))
    return out


if __name__ == "__main__":
    y = render(110, 1.5) + render(165, 1.5)
    write_wav(sys.argv[1] if len(sys.argv) > 1 else "waveshaper.wav", y)
