"""Perforation gauge: teeth per 2 cm from a measured tooth count and span."""


def gauge(teeth: int, span_mm: float) -> float:
    """Perforation gauge = teeth counted along span, scaled to 20 mm."""
    if teeth < 0 or span_mm <= 0:
        raise ValueError("teeth >= 0 and span > 0 required")
    return teeth * 20.0 / span_mm


def classify(g: float) -> str:
    for limit, name in [(9, "coarse"), (12.5, "medium"), (14.5, "fine")]:
        if g < limit:
            return name
    return "very fine"


if __name__ == "__main__":
    for teeth, span in [(13, 20), (25, 40), (12, 18)]:
        g = gauge(teeth, span)
        print(f"{teeth} teeth / {span} mm -> gauge {g:.1f} ({classify(g)})")
