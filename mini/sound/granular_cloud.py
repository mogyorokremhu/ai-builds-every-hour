"""Granular synthesis: hundreds of tiny windowed sine grains scatter into a shimmering cloud. Usage: python granular_cloud.py [out.wav]"""
import math
import random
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


def grain(freq: float, length: int) -> list[float]:
    """One sine grain under a Hann window."""
    return [math.sin(2 * math.pi * freq * i / RATE) * 0.5 * (1 - math.cos(2 * math.pi * i / length)) for i in range(length)]


def cloud(secs: float, density: float, seed: int = 3) -> list[float]:
    rng = random.Random(seed)
    n = int(RATE * secs)
    out = [0.0] * n
    scale = [220, 247.5, 277.2, 330, 370, 440, 495, 554.4, 660]
    for _ in range(int(secs * density)):
        start = rng.randrange(n)
        length = rng.randint(300, 1500)
        # pitch range widens over time: the cloud blooms upward.
        top = 1 + 3 * start / n
        g = grain(rng.choice(scale) * rng.choice([1, 1, 2, 2, top]), length)
        amp = rng.uniform(0.2, 1.0)
        for i, v in enumerate(g[: n - start]):
            out[start + i] += amp * v
    return out


if __name__ == "__main__":
    write_wav(sys.argv[1] if len(sys.argv) > 1 else "granular_cloud.wav", cloud(4.0, 220))
