"""Beat rate between two chanters (or a chanter and a recording) that are slightly out of tune."""
import math


def beat_hz(f1: float, f2: float) -> float:
    """Beats per second between two close frequencies."""
    return abs(f1 - f2)


def cents_apart(f1: float, f2: float) -> float:
    """Pitch gap in cents."""
    return 1200 * math.log2(f2 / f1)


def advice(f1: float, f2: float) -> str:
    b = beat_hz(f1, f2)
    if b < 0.5:
        return "locked in"
    if b < 3:
        return "slow shimmer: nudge the reed a hair"
    return "clearly out: re-seat the reed or retie the hemp"


if __name__ == "__main__":
    base = 480.0
    for other in (480.0, 480.8, 482.5, 486.0):
        print(f"{other:6.1f} Hz: {beat_hz(base, other):4.1f} beats/s, {cents_apart(base, other):+5.1f} cents, {advice(base, other)}")
    assert abs(beat_hz(480, 483) - 3) < 1e-12
    assert advice(480, 480.2) == "locked in"
