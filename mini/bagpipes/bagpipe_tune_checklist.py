"""Pre-performance tuning checklist: compares measured drone/chanter pitches with targets."""

TARGETS = {"bass drone": 110.0, "tenor drone 1": 220.0, "tenor drone 2": 220.0, "chanter low A": 440.0}


def cents(measured: float, target: float) -> float:
    import math
    return 1200 * math.log2(measured / target)


def checklist(measured: dict[str, float], tolerance: float = 3.0) -> list[str]:
    """One line per instrument: OK, or the direction and size of the correction."""
    out = []
    for name, target in TARGETS.items():
        c = cents(measured[name], target)
        if abs(c) <= tolerance:
            out.append(f"{name}: OK ({c:+.1f} c)")
        else:
            out.append(f"{name}: {'lengthen' if c > 0 else 'shorten'} drone/reed ({c:+.1f} c)" if "drone" in name
                       else f"{name}: {'tape holes/soften' if c > 0 else 'raise reed'} ({c:+.1f} c)")
    return out


if __name__ == "__main__":
    m = {"bass drone": 110.2, "tenor drone 1": 218.0, "tenor drone 2": 220.1, "chanter low A": 446.0}
    for line in checklist(m):
        print(line)
    assert checklist({k: v for k, v in TARGETS.items()})[0].endswith("(+0.0 c)")
