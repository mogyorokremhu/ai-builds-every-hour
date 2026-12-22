"""Convert chanter note frequencies to cents above low A, to compare tunings."""
import math

NOTES = ["low G", "low A", "B", "C", "D", "E", "F", "high G", "high A"]
JUST_RATIOS = [9 / 10, 1, 9 / 8, 5 / 4, 4 / 3, 3 / 2, 5 / 3, 9 / 5, 2]


def cents(freq: float, ref: float) -> float:
    """Interval from `ref` to `freq` in cents (1200 per octave)."""
    return 1200 * math.log2(freq / ref)


def just_scale_cents() -> dict:
    """Cents above low A for each note of the just-intonation chanter scale."""
    return {n: cents(r, 1.0) for n, r in zip(NOTES, JUST_RATIOS)}


def deviation(measured: dict, low_a: float) -> dict:
    """Cents each measured note (Hz) sits above/below its just target."""
    target = just_scale_cents()
    return {n: cents(f, low_a) - target[n] for n, f in measured.items() if n in target}


if __name__ == "__main__":
    for name, c in just_scale_cents().items():
        print(f"{name:7s} {c:7.1f} cents")
    print(deviation({"B": 495.0, "C": 555.0}, 440.0))
