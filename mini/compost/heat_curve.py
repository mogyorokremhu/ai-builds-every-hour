"""Hot compost pile temperature over time (rise, plateau, cool, turn bump)."""
import math


def pile_temp(day: float, ambient: float = 15.0, peak: float = 65.0, turns: tuple[int, ...] = ()) -> float:
    """Temperature in C on a given day; each turn re-heats with a smaller bump."""
    t = ambient + (peak - ambient) * (1 - math.exp(-day / 2.5)) * math.exp(-max(0, day - 12) / 20)
    for i, d in enumerate(turns):
        if day > d:
            t += 10 * 0.6 ** i * math.exp(-(day - d) / 3)
    return t


def days_above(threshold: float, turns: tuple[int, ...] = (), horizon: int = 120) -> int:
    return sum(1 for d in range(horizon) if pile_temp(d, turns=turns) >= threshold)


if __name__ == "__main__":
    for turns in ((), (10, 20, 30)):
        print(f"turns={turns}: {days_above(55, turns)} days at 55C or more")
    for d in range(0, 61, 10):
        print(f"day {d:2}: {pile_temp(d, turns=(10, 20, 30)):5.1f} C  " + "#" * int(pile_temp(d, turns=(10, 20, 30)) / 2))
