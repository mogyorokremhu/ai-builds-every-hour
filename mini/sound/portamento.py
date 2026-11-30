"""Portamento: a sine glides between notes with smooth frequency slides. Usage: python portamento.py [out.wav]"""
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


def glide(notes: list[float], note_s: float = 0.5, slide_s: float = 0.12) -> list[float]:
    out, phase = [], 0.0
    n = int(RATE * note_s)
    sl = int(RATE * slide_s)
    prev = notes[0]
    for f in notes:
        for i in range(n):
            t = min(i / sl, 1.0) if sl else 1.0
            freq = prev + (f - prev) * t
            phase += 2 * math.pi * freq / RATE
            out.append(math.sin(phase) * min(1.0, (n - i) / 400))
        prev = f
    return out


if __name__ == "__main__":
    write_wav(sys.argv[1] if len(sys.argv) > 1 else "portamento.wav", glide([262, 392, 330, 523, 294]))
