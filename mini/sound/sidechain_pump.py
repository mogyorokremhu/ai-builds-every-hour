"""Sidechain pump: a pad's volume ducks on every kick beat. Usage: python sidechain_pump.py [out.wav]"""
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


def render(bpm: float = 120, beats: int = 8) -> list[float]:
    beat = int(RATE * 60 / bpm)
    out = []
    for b in range(beats):
        for i in range(beat):
            t = i / RATE
            duck = 1 - math.exp(-i / (beat * 0.35))  # 0 at kick, recovers to ~1
            pad = sum(math.sin(2 * math.pi * f * (b * beat + i) / RATE) for f in (110, 138.6, 164.8)) / 3
            kick = math.sin(2 * math.pi * (50 + 120 * math.exp(-t * 30)) * t) * math.exp(-t * 12)
            out.append(0.6 * pad * duck + 0.9 * kick)
    return out


if __name__ == "__main__":
    write_wav(sys.argv[1] if len(sys.argv) > 1 else "sidechain_pump.wav", render())
