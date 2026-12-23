"""Discharge over an ogee spillway crest: Q = C * L * H^1.5 (SI units)."""


def discharge(length_m: float, head_m: float, c: float = 2.18) -> float:
    """Flow in m^3/s for crest length `length_m` and head `head_m` over the crest."""
    if length_m <= 0 or head_m < 0:
        raise ValueError("length must be positive and head non-negative")
    return c * length_m * head_m ** 1.5


def head_for_flow(length_m: float, q: float, c: float = 2.18) -> float:
    """Head needed to pass flow `q`."""
    return (q / (c * length_m)) ** (2 / 3)


if __name__ == "__main__":
    for h in (0.5, 1, 2, 3):
        print(f"head {h:>3} m -> {discharge(40, h):8.1f} m^3/s over a 40 m crest")
    print(f"1000 m^3/s needs {head_for_flow(40, 1000):.2f} m of head")
