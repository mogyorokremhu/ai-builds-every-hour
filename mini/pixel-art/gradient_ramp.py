"""Build smooth colour ramps between RGB stops and print them as ANSI-free hex swatches."""


def lerp(a: int, b: int, t: float) -> int:
    return round(a + (b - a) * t)


def ramp(stops: list[tuple[int, int, int]], steps: int) -> list[tuple[int, int, int]]:
    """Piecewise-linear ramp through stops with `steps` colours."""
    out = []
    segs = len(stops) - 1
    for i in range(steps):
        pos = i / (steps - 1) * segs
        k = min(int(pos), segs - 1)
        t = pos - k
        out.append(tuple(lerp(stops[k][c], stops[k + 1][c], t) for c in range(3)))
    return out


if __name__ == "__main__":
    fire = ramp([(0, 0, 0), (200, 30, 0), (255, 200, 0), (255, 255, 255)], 12)
    print(" ".join("#%02x%02x%02x" % c for c in fire))
