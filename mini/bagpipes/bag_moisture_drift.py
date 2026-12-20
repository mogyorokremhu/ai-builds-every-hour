"""Toy model of reed pitch drift as moisture builds up during a playing session."""
import math


def pitch_after(minutes: float, start_hz: float = 480.0, drift_cents: float = -18.0, tau_min: float = 12.0) -> float:
    """Pitch (Hz) after `minutes`; moisture saturates exponentially, flattening the reed."""
    c = drift_cents * (1 - math.exp(-minutes / tau_min))
    return start_hz * 2 ** (c / 1200)


if __name__ == "__main__":
    for m in (0, 5, 10, 20, 40, 60):
        print(f"{m:3d} min: {pitch_after(m):7.2f} Hz")
