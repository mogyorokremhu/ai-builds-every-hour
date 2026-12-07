"""Estimate wedging time and effort for a batch of clay."""


def wedging_minutes(kg: float, kg_per_min: float = 1.5) -> float:
    """Minutes to wedge `kg` of clay at a given pace."""
    if kg < 0 or kg_per_min <= 0:
        raise ValueError("kg must be >= 0 and pace > 0")
    return kg / kg_per_min


def balls(total_kg: float, ball_kg: float) -> tuple[int, float]:
    """Whole balls of `ball_kg` from `total_kg`, and leftover kg."""
    n = int(total_kg // ball_kg)
    return n, round(total_kg - n * ball_kg, 3)


if __name__ == "__main__":
    n, left = balls(25, 0.5)
    print(f"25 kg -> {n} balls of 0.5 kg, {left} kg left")
    print(f"wedging time: {wedging_minutes(25):.1f} min")
