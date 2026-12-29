"""Rope strength remaining after common knots. Run: python knot_strength.py."""

KNOT_EFFICIENCY = {"none": 1.00, "bowline": 0.65, "figure eight": 0.75, "clove hitch": 0.60, "overhand": 0.50}


def working_strength(rating_kg: float, knot: str) -> float:
    """Remaining breaking strength after tying the given knot."""
    return rating_kg * KNOT_EFFICIENCY[knot]


if __name__ == "__main__":
    for knot in KNOT_EFFICIENCY:
        print(f"{knot:13s} {working_strength(400, knot):6.1f} kg of 400")
