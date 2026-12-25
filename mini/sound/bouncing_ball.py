"""Bouncing ball: clicks that speed up as the bounces lose energy. Usage: python bouncing_ball.py [out.wav]"""
import math
import struct
import sys
import wave

RATE = 22050


def bounce_times(height_s: float = 0.6, restitution: float = 0.72, min_gap: float = 0.02) -> list[float]:
    """Times of each impact; each flight time shrinks by `restitution`."""
    times, t, flight = [], 0.0, height_s
    while flight > min_gap:
        t += flight
        times.append(t)
        flight *= restitution
    return times


def thud(freq: float, secs: float = 0.08) -> list[float]:
    n = int(RATE * secs)
    return [math.exp(-40 * i / n) * math.sin(2 * math.pi * freq * i / RATE) for i in range(n)]


def render() -> list[float]:
    times = bounce_times()
    out = [0.0] * (int(RATE * (times[-1] + 0.2)))
    for k, t in enumerate(times):
        for i, v in enumerate(thud(180 + 15 * k)):
            j = int(t * RATE) + i
            if j < len(out):
                out[j] += v * 0.9 ** k
    return out


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "bouncing_ball.wav"
    y = render()
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, v)) * 20000)) for v in y))
    print(f"wrote {path} with {len(bounce_times())} bounces")
