"""Buzz harmonics: a kazoo adds a rich harmonic series; show the first few partials of a hummed note."""


def partials(f0: float, count: int = 8, rolloff: float = 1.0) -> list[tuple[float, float]]:
    """(frequency, relative amplitude) with amplitude 1/k**rolloff."""
    return [(f0 * k, 1 / k**rolloff) for k in range(1, count + 1)]


if __name__ == "__main__":
    for f, a in partials(196.0, 6, 0.8):
        print(f"{f:7.1f} Hz  {'#' * int(a * 20)}")
