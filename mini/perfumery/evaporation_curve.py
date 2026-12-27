"""Model how much of a scent remains over time using exponential evaporation."""


def remaining(initial: float, half_life_h: float, hours: float) -> float:
    """Amount left after `hours`, given the ingredient's half-life in hours."""
    if half_life_h <= 0:
        raise ValueError("half-life must be positive")
    return initial * 0.5 ** (hours / half_life_h)


def time_to_fraction(half_life_h: float, fraction: float) -> float:
    """Hours until only `fraction` (0-1 exclusive) of the scent is left."""
    import math
    if not 0 < fraction < 1:
        raise ValueError("fraction must be between 0 and 1")
    return half_life_h * math.log2(1 / fraction)


if __name__ == "__main__":
    for name, hl in {"bergamot": 1.0, "rose": 4.0, "sandalwood": 12.0}.items():
        print(f"{name:11s} 50% at {hl}h, 10% at {time_to_fraction(hl, 0.1):.1f}h, after 6h: {remaining(100, hl, 6):.1f}")
