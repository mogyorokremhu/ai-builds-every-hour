"""Interpret daily hive scale readings: nectar gain, consumption and trend."""


def classify(delta_kg: float) -> str:
    """Name a day's overnight-to-evening weight change."""
    if delta_kg > 1.0:
        return "strong flow"
    if delta_kg > 0.2:
        return "light flow"
    if delta_kg > -0.2:
        return "steady"
    return "consuming stores"


def trend(weights: list[float]) -> float:
    """Average kg change per day over the series."""
    if len(weights) < 2:
        return 0.0
    return (weights[-1] - weights[0]) / (len(weights) - 1)


def main() -> None:
    w = [32.0, 32.6, 33.9, 34.3, 34.2, 33.9, 34.8]
    for a, b in zip(w, w[1:]):
        print(f"{b - a:+.1f} kg  {classify(b - a)}")
    print(f"trend: {trend(w):+.2f} kg/day")


if __name__ == "__main__":
    main()
