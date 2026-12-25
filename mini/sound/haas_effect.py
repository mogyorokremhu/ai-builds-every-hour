"""Haas effect: delaying one channel by a few ms moves a mono sound to one side. Usage: python haas_effect.py [out.wav]"""
import math
import struct
import sys
import wave

RATE = 22050


def tone(freq: float = 440.0, secs: float = 0.6) -> list[float]:
    n = int(RATE * secs)
    return [math.exp(-4 * i / n) * math.sin(2 * math.pi * freq * i / RATE) for i in range(n)]


def haas(x: list[float], delay_ms: float, to_right: bool = True) -> tuple[list[float], list[float]]:
    """Return (left, right); the delayed channel is perceived as the quieter, later side."""
    d = int(RATE * delay_ms / 1000)
    late = [0.0] * d + x
    early = x + [0.0] * d
    return (early, late) if to_right else (late, early)


def sweep_stereo() -> tuple[list[float], list[float]]:
    left: list[float] = []
    right: list[float] = []
    for ms, side in ((0.0, True), (5.0, True), (15.0, True), (5.0, False), (15.0, False)):
        l, r = haas(tone(), ms, side)
        left += l + [0.0] * 2000
        right += r + [0.0] * 2000
    return left, right


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "haas_effect.wav"
    l, r = sweep_stereo()
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<hh", int(a * 12000), int(b * 12000)) for a, b in zip(l, r)))
    print(f"wrote {path}: delays of 0/5/15 ms steer the tone right then left")
