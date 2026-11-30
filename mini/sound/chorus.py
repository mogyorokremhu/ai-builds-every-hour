"""Chorus effect: several short modulated delay taps mixed with a saw. Usage: python chorus.py [out.wav]"""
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


def saw(freq: float, secs: float) -> list[float]:
    n = int(RATE * secs)
    return [2 * ((freq * i / RATE) % 1.0) - 1 for i in range(n)]


def chorus(x: list[float], voices: int = 3, depth_ms: float = 6.0, base_ms: float = 20.0) -> list[float]:
    out = []
    for i in range(len(x)):
        s = x[i]
        for v in range(voices):
            lfo = math.sin(2 * math.pi * (0.4 + 0.17 * v) * i / RATE + v)
            d = (base_ms + depth_ms * lfo) * RATE / 1000
            j = i - d
            if j >= 0:
                k = int(j)
                frac = j - k
                nxt = x[k + 1] if k + 1 < len(x) else x[k]
                s += x[k] * (1 - frac) + nxt * frac
        out.append(s / (voices + 1))
    return out


if __name__ == "__main__":
    write_wav(sys.argv[1] if len(sys.argv) > 1 else "chorus.wav", chorus(saw(220.0, 3.0)))
