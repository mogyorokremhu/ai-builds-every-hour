"""Pest snail boom model: logistic growth driven by leftover food."""


def step(pop: float, food_g: float, capacity_per_g: float = 40.0, rate: float = 0.25) -> float:
    """One week of logistic growth with a carrying capacity set by weekly leftover food."""
    cap = max(1.0, food_g * capacity_per_g)
    return max(0.0, pop + rate * pop * (1 - pop / cap))


def simulate(pop: float, food_g: float, weeks: int) -> list[float]:
    out = [pop]
    for _ in range(weeks):
        out.append(step(out[-1], food_g))
    return out


def weeks_to_double(pop: float, food_g: float, limit: int = 200) -> int | None:
    p = pop
    for w in range(1, limit + 1):
        p = step(p, food_g)
        if p >= 2 * pop:
            return w
    return None


if __name__ == "__main__":
    a = simulate(5, 2.0, 20)
    b = simulate(5, 0.5, 20)
    assert a[-1] > b[-1] and max(a) <= 80.5
    print(f"5 snails, 2 g left over/week -> {a[-1]:.0f} after 20 weeks; 0.5 g -> {b[-1]:.0f}; doubling in {weeks_to_double(5, 2.0)} weeks")
