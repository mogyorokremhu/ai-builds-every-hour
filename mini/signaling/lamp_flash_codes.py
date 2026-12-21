"""Lighthouse-style flash characters: build and describe a light's repeating pattern."""
# Each pattern is a list of (on_seconds, off_seconds); the sequence repeats.


def fixed_flash(on: float, period: float) -> list[tuple[float, float]]:
    return [(on, period - on)]


def group_flash(n: int, on: float, off: float, period: float) -> list[tuple[float, float]]:
    """n flashes then a long eclipse so the whole group fills `period`."""
    used = n * on + (n - 1) * off
    if used >= period:
        raise ValueError("group does not fit in the period")
    pat = [(on, off)] * (n - 1) + [(on, period - used)]
    return pat


def period(pattern: list[tuple[float, float]]) -> float:
    return sum(a + b for a, b in pattern)


def describe(pattern: list[tuple[float, float]]) -> str:
    n = len(pattern)
    kind = "Fl" if n == 1 else f"Fl({n})"
    return f"{kind} {period(pattern):g}s"


def waveform(pattern: list[tuple[float, float]], step: float = 0.5, cycles: int = 2) -> str:
    out = ""
    for _ in range(cycles):
        for on, off in pattern:
            out += "#" * round(on / step) + "_" * round(off / step)
    return out


if __name__ == "__main__":
    for p in (fixed_flash(1.0, 5.0), group_flash(2, 0.5, 1.5, 10.0), group_flash(3, 0.5, 1.0, 15.0)):
        print(f"{describe(p):10s} {waveform(p)}")
