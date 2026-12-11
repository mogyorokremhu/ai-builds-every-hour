"""Cast-off length: estimate yarn tail needed to bind off a row (about 3x the edge width)."""


def tail_length(edge_cm: float, factor: float = 3.0, extra_cm: float = 15.0) -> float:
    """Tail in cm: ``factor`` times the edge plus ``extra_cm`` for weaving in."""
    if edge_cm <= 0:
        raise ValueError("edge must be positive")
    return edge_cm * factor + extra_cm


if __name__ == "__main__":
    for w in (20, 40, 100):
        print(f"{w} cm edge -> tail {tail_length(w):.0f} cm")
