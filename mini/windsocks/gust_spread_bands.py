"""Classify a series of wind readings into calm/steady/gusty bands by gust spread."""


def classify(readings: list[float]) -> str:
    """Return 'calm', 'steady' or 'gusty' from the spread between max and mean."""
    mean = sum(readings) / len(readings)
    if mean < 2:
        return "calm"
    spread = (max(readings) - mean) / mean
    return "steady" if spread < 0.3 else "gusty"


if __name__ == "__main__":
    for series in ([1, 1.5, 1], [10, 11, 10, 12], [8, 20, 6, 18]):
        print(series, "->", classify(series))
