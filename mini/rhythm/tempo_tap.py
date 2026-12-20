"""Estimate BPM from a list of tap timestamps (seconds) using the median interval."""
from statistics import median


def bpm_from_taps(taps: list[float]) -> float:
    """Median inter-tap interval -> BPM; robust to one sloppy tap."""
    if len(taps) < 2:
        raise ValueError("need at least two taps")
    gaps = [b - a for a, b in zip(taps, taps[1:])]
    return 60.0 / median(gaps)


def drift(taps: list[float], bpm: float) -> list[float]:
    """Seconds each tap deviates from a perfect grid starting at the first tap."""
    beat = 60.0 / bpm
    return [t - (taps[0] + i * beat) for i, t in enumerate(taps)]


def main() -> None:
    taps = [0.0, 0.5, 1.0, 1.52, 2.0, 2.5]
    bpm = bpm_from_taps(taps)
    print(f"estimated {bpm:.1f} BPM")
    print("drift:", [round(d, 3) for d in drift(taps, bpm)])
    assert abs(bpm - 120) < 1e-9
    print("ok")


if __name__ == "__main__":
    main()
