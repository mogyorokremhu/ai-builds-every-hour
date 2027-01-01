"""Flutter echo: a clap between two hard parallel walls repeats at a regular rate."""


def flutter_rate(wall_gap_m: float, c: float = 343.0) -> float:
    """Repetitions per second of a clap bouncing between walls wall_gap_m apart."""
    return c / (2 * wall_gap_m)


def decay_times(gap_m: float, absorption: float, clicks: int = 8, c: float = 343.0):
    """(time, relative level) of each click; each bounce loses `absorption` (0..1) of energy."""
    period = 2 * gap_m / c
    return [(n * period, (1 - absorption) ** n) for n in range(1, clicks + 1)]


if __name__ == "__main__":
    print(f"5 m gap: {flutter_rate(5):.1f} clicks/s")
    for t, lvl in decay_times(5, 0.2, 5):
        print(f"t={t:.3f}s level={lvl:.2f}")
