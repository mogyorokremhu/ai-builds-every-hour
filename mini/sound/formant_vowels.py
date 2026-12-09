"""Formant synthesis: a buzzy glottal pulse filtered by resonators sings the vowels A-E-I-O-U. Usage: python formant_vowels.py [out.wav]"""
import math
import struct
import sys
import wave

RATE = 22050
# (F1, F2, F3) in Hz for each vowel, roughly an adult male voice.
VOWELS = {"a": (730, 1090, 2440), "e": (530, 1840, 2480), "i": (270, 2290, 3010), "o": (570, 840, 2410), "u": (300, 870, 2240)}


def write_wav(path: str, y: list[float]) -> None:
    peak = max(abs(v) for v in y) or 1.0
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(20000 * v / peak)) for v in y))
    print("wrote", path, len(y), "samples")


def resonator(x: list[float], freq: float, bw: float) -> list[float]:
    """Two-pole band-pass resonator."""
    r = math.exp(-math.pi * bw / RATE)
    a1, a2 = 2 * r * math.cos(2 * math.pi * freq / RATE), -r * r
    y1 = y2 = 0.0
    out = []
    for v in x:
        y = (1 - r) * v + a1 * y1 + a2 * y2
        out.append(y)
        y2, y1 = y1, y
    return out


def vowel(name: str, pitch: float, secs: float) -> list[float]:
    n = int(RATE * secs)
    src = [(1.0 if (i * pitch / RATE) % 1.0 < 0.04 else 0.0) - 0.04 for i in range(n)]
    mix = [0.0] * n
    for (f, gain) in zip(VOWELS[name], (1.0, 0.6, 0.3)):
        for i, v in enumerate(resonator(src, f, 80)):
            mix[i] += gain * v
    return [v * min(1.0, i / 600, (n - i) / 600) for i, v in enumerate(mix)]


if __name__ == "__main__":
    out: list[float] = []
    for v, p in zip("aeiou", (110, 123, 131, 147, 165)):
        out += vowel(v, p, 0.5)
    write_wav(sys.argv[1] if len(sys.argv) > 1 else "formant_vowels.wav", out)
