"""Additive synthesis: build a clarinet-like tone from odd harmonics. Usage: python additive.py [out.wav]"""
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


def additive(freq: float, secs: float, harmonics: dict[int, float]) -> list[float]:
    n = int(RATE * secs)
    out = []
    for i in range(n):
        env = min(1.0, i / 800) * math.exp(-1.5 * i / n)
        out.append(env * sum(a * math.sin(2 * math.pi * freq * h * i / RATE) for h, a in harmonics.items()))
    return out


if __name__ == "__main__":
    odd = {1: 1.0, 3: 0.5, 5: 0.3, 7: 0.15, 9: 0.08}
    y = []
    for f in (220.0, 277.2, 329.6, 440.0):
        y += additive(f, 0.7, odd)
    write_wav(sys.argv[1] if len(sys.argv) > 1 else "additive.wav", y)
