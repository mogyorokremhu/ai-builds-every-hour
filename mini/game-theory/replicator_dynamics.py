"""Replicator dynamics for the Hawk-Dove game: watch strategy shares evolve to the mixed equilibrium."""


def payoff(a: str, b: str, v: float, c: float) -> float:
    """Payoff to strategy ``a`` against ``b`` (H = hawk, D = dove); v = prize, c = fight cost."""
    if a == "H":
        return (v - c) / 2 if b == "H" else v
    return 0.0 if b == "H" else v / 2


def step(x: float, v: float, c: float, dt: float = 0.1) -> float:
    """One Euler step of dx/dt = x(1-x)(f_H - f_D) where x is the hawk share."""
    f_h = x * payoff("H", "H", v, c) + (1 - x) * payoff("H", "D", v, c)
    f_d = x * payoff("D", "H", v, c) + (1 - x) * payoff("D", "D", v, c)
    return min(1.0, max(0.0, x + dt * x * (1 - x) * (f_h - f_d)))


def main() -> None:
    v, c = 2.0, 6.0
    print(f"Hawk-Dove v={v} c={c}; predicted equilibrium hawk share v/c = {v / c:.3f}")
    for start in (0.05, 0.5, 0.95):
        x = start
        for _ in range(400):
            x = step(x, v, c)
        print(f"start {start:.2f} -> {x:.3f}  {'#' * round(x * 40)}")


if __name__ == "__main__":
    main()
