"""Soil-moisture simulation: rain, evaporation and a watering threshold."""
import random


def simulate(days: int = 30, threshold: float = 30.0, seed: int = 7) -> tuple[list[float], int]:
    """Return daily moisture (0-100) and the number of watering events."""
    rng = random.Random(seed)
    moisture, waterings, history = 60.0, 0, []
    for _ in range(days):
        moisture -= rng.uniform(3, 8)          # evaporation + uptake
        if rng.random() < 0.2:                 # rainy day
            moisture += rng.uniform(10, 30)
        if moisture < threshold:
            moisture, waterings = 70.0, waterings + 1
        moisture = max(0.0, min(100.0, moisture))
        history.append(moisture)
    return history, waterings


def main() -> None:
    hist, n = simulate()
    for day, m in enumerate(hist, 1):
        print(f"day {day:2d} {'#' * int(m / 2):<50} {m:5.1f}")
    print(f"watered {n} times")


if __name__ == "__main__":
    main()
