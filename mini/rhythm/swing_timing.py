"""Swing: shift off-beat eighth notes later by a swing ratio and report timings in ms."""


def swing_offsets(bpm: float, ratio: float = 2.0, beats: int = 4) -> list[float]:
    """Onset times (ms) of eighth notes with a long:short ratio (1.0 = straight, 2.0 = triplet swing)."""
    if bpm <= 0 or ratio < 1:
        raise ValueError("bpm > 0 and ratio >= 1 required")
    beat = 60000.0 / bpm
    long_part = beat * ratio / (ratio + 1)
    out = []
    for b in range(beats):
        out.append(b * beat)
        out.append(b * beat + long_part)
    return out


def main() -> None:
    straight = swing_offsets(120, 1.0, 2)
    triplet = swing_offsets(120, 2.0, 2)
    print("straight:", [round(t) for t in straight])
    print("triplet :", [round(t) for t in triplet])
    assert [round(t) for t in straight] == [0, 250, 500, 750]
    assert round(triplet[1]) == 333
    print("ok")


if __name__ == "__main__":
    main()
