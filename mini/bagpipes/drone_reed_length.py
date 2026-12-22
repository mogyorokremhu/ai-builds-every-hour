"""Estimate drone reed tongue length adjustments from a pitch error."""


def length_change_mm(cents_error: float, mm_per_semitone: float = 3.0) -> float:
    """Positive = lengthen the vibrating tongue (flatter). Negative error (flat) needs shortening."""
    return -cents_error / 100 * mm_per_semitone


def advice(cents_error: float) -> str:
    mm = length_change_mm(cents_error)
    if abs(cents_error) < 3:
        return "in tune; leave the reed alone"
    verb = "shorten" if mm < 0 else "lengthen"
    return f"{verb} the tongue by about {abs(mm):.2f} mm"


if __name__ == "__main__":
    for e in (-20, -5, 0, 8, 25):
        print(f"{e:+4d} cents: {advice(e)}")
