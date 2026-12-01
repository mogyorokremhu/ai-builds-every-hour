"""Inharmonic bell chime: sum of decaying partials at bell-like ratios. Usage: python bell_chime.py [out.wav]"""
import math
import struct
import sys
import wave

RATE = 22050
PARTIALS = [(0.56, 1.0, 1.0), (0.92, 0.6, 0.9), (1.19, 0.4, 0.8), (1.71, 0.3, 0.6), (2.0, 0.5, 0.5), (2.74, 0.2, 0.4), (3.0, 0.2, 0.35)]


def write_wav(path: str, y: list[float]) -> None:
    peak = max(abs(v) for v in y) or 1.0
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(20000 * v / peak)) for v in y))
    print("wrote", path, len(y), "samples")


def bell(f0: float, secs: float) -> list[float]:
    n = int(RATE * secs)
    out = []
    for i in range(n):
        t = i / RATE
        out.append(sum(a * math.exp(-t * (2.0 + 3.0 * r) / d) * math.sin(2 * math.pi * f0 * r * t) for r, a, d in PARTIALS))
    return out


if __name__ == "__main__":
    song = []
    for f in (523.25, 659.25, 783.99, 1046.5):
        note = bell(f, 1.5)
        song += [0.0] * (RATE // 8) if song else []
        song += note
    write_wav(sys.argv[1] if len(sys.argv) > 1 else "bell_chime.wav", song)
