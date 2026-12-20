"""Beats-per-minute ranges for pipe-band tune types, with a step-length check at a given pace."""

TEMPOS = {"2/4 march": (72, 84), "6/8 march": (76, 90), "strathspey": (120, 140), "reel": (66, 80), "jig": (110, 128)}


def in_range(kind: str, bpm: float) -> bool:
    lo, hi = TEMPOS[kind]
    return lo <= bpm <= hi


def stride_seconds(bpm: float, steps_per_beat: int = 1) -> float:
    """Seconds between steps at a tempo."""
    return 60.0 / (bpm * steps_per_beat)


if __name__ == "__main__":
    for k, (lo, hi) in TEMPOS.items():
        print(f"{k:10s} {lo:3d}-{hi:3d} bpm  step {stride_seconds(lo):.3f}-{stride_seconds(hi):.3f} s")
    assert in_range("jig", 120) and not in_range("reel", 100)
    assert abs(stride_seconds(60) - 1.0) < 1e-9
