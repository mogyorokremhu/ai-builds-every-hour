"""Comb filter: adding a delayed copy of noise carves evenly spaced notches. Usage: python comb_filter.py [out.wav]"""
import math
import random
import struct
import sys
import wave

RATE = 22050


def comb(x: list[float], delay: int, gain: float = 0.9) -> list[float]:
    """Feed-forward comb: y[n] = x[n] + gain * x[n - delay]; notches at odd multiples of RATE/(2*delay)."""
    return [x[i] + (gain * x[i - delay] if i >= delay else 0.0) for i in range(len(x))]


def notch_frequencies(delay: int, count: int = 4) -> list[float]:
    return [(2 * k + 1) * RATE / (2 * delay) for k in range(count)]


def noise(secs: float = 1.5, seed: int = 3) -> list[float]:
    rng = random.Random(seed)
    return [rng.uniform(-1, 1) for _ in range(int(RATE * secs))]


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "comb_filter.wav"
    src = noise()
    y: list[float] = []
    for delay in (100, 50, 25, 12):  # shorter delay -> wider notch spacing
        seg = comb(src[: RATE // 2], delay)
        y += seg
    peak = max(abs(v) for v in y)
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(v / peak * 12000)) for v in y))
    print(f"wrote {path}; first notches for delay 100: {[round(f) for f in notch_frequencies(100)]} Hz")
