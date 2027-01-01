"""Echo times for a shout between two parallel canyon walls."""


def canyon_echoes(left_m: float, right_m: float, c: float = 343.0, count: int = 6) -> list[float]:
    """Arrival times (s) of the first `count` echoes for a speaker standing between two walls.

    Paths: one bounce off each wall, then bounces that visit both walls alternately.
    """
    width = left_m + right_m
    paths = {2 * left_m, 2 * right_m}
    k = 1
    while len(paths) < count:
        paths.add(2 * left_m + 2 * k * width)
        paths.add(2 * right_m + 2 * k * width)
        paths.add(2 * k * width)
        k += 1
    return sorted(p / c for p in paths)[:count]


if __name__ == "__main__":
    for i, t in enumerate(canyon_echoes(120, 200), 1):
        print(f"echo {i}: {t:.2f} s")
