"""Strength retained by common knots, as a fraction of the rope's breaking strength."""

KNOT_EFFICIENCY = {
    "none": 1.00,
    "bowline": 0.65,
    "figure_eight": 0.75,
    "clove_hitch": 0.65,
    "overhand": 0.60,
    "sheet_bend": 0.55,
    "reef": 0.45,
    "round_turn_two_half_hitches": 0.70,
}


def knotted_strength(breaking_kn: float, knot: str) -> float:
    """Breaking strength after tying the named knot."""
    return breaking_kn * KNOT_EFFICIENCY[knot]


def best_knot(candidates: list[str]) -> str:
    """The strongest knot among the candidates."""
    return max(candidates, key=KNOT_EFFICIENCY.__getitem__)


if __name__ == "__main__":
    for knot, eff in sorted(KNOT_EFFICIENCY.items(), key=lambda kv: -kv[1]):
        print(f"{knot:28s} {eff:4.0%}  ({knotted_strength(20.0, knot):5.1f} kN of 20.0)")
