"""Harmonic series of the three Highland drones and where they line up with chanter notes."""
import math


def drone_hz(low_a: float = 480.0) -> dict:
    """Tenor drones sound one octave below low A, the bass drone two octaves below."""
    return {"tenor1": low_a / 2, "tenor2": low_a / 2, "bass": low_a / 4}


def nearest_harmonic(freq: float, drone: float, max_n: int = 16):
    """Return (n, harmonic_hz, cents_off) of the drone harmonic closest to `freq`."""
    n = max(1, min(max_n, round(freq / drone)))
    h = drone * n
    return n, h, 1200 * math.log2(freq / h)


if __name__ == "__main__":
    notes = {"low G": 427.0, "low A": 480.0, "B": 540.0, "C#": 600.0, "D": 640.0, "E": 720.0, "F#": 800.0}
    bass = drone_hz()["bass"]
    for name, f in notes.items():
        n, h, c = nearest_harmonic(f, bass)
        print(f"{name:6s} {f:6.1f} Hz ~ harmonic {n:2d} of bass ({h:6.1f} Hz, {c:+6.1f} cents)")
