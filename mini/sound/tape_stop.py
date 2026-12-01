"""Tape-stop effect: a saw chord slows down and pitch-drops to a halt. Usage: python tape_stop.py [out.wav]"""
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


def tape_stop(freqs: list[float], hold: float, stop: float) -> list[float]:
    """Hold the chord, then decelerate the phase speed to zero over `stop` seconds."""
    n_hold, n_stop = int(RATE * hold), int(RATE * stop)
    phases = [0.0] * len(freqs)
    out = []
    for i in range(n_hold + n_stop):
        speed = 1.0 if i < n_hold else (1 - (i - n_hold) / n_stop) ** 2
        s = 0.0
        for k, f in enumerate(freqs):
            phases[k] = (phases[k] + f * speed / RATE) % 1.0
            s += 2 * phases[k] - 1
        out.append(s / len(freqs))
    return out


if __name__ == "__main__":
    write_wav(sys.argv[1] if len(sys.argv) > 1 else "tape_stop.wav", tape_stop([220, 277.2, 329.6], 0.8, 1.2))
