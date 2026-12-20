"""Rough estimate of piper stamina: how long a tune set can be played before breath/arm fatigue."""


def fatigue_after(minutes: float, effort: float = 1.0, fitness: float = 1.0) -> float:
    """Fatigue 0..1; effort scales load (1.0 = steady march), fitness divides it."""
    load = effort / max(fitness, 0.1)
    return min(1.0, 0.012 * load * minutes)


def max_set_minutes(effort: float = 1.0, fitness: float = 1.0, limit: float = 0.7) -> float:
    """Minutes until fatigue reaches `limit` (steady pressure typically falters past ~0.7)."""
    return limit / (0.012 * effort / max(fitness, 0.1))


if __name__ == "__main__":
    for name, e in (("slow air", 0.6), ("march", 1.0), ("jig set", 1.3), ("competition", 1.6)):
        print(f"{name:12s} sustainable ~{max_set_minutes(e):5.1f} min; fatigue at 30 min: {fatigue_after(30, e):.2f}")
