"""Convert a run of bar/space widths (in pixels) to module counts given a scan's module size."""


def to_modules(widths: list[float], module: float) -> list[int]:
    return [max(1, round(w / module)) for w in widths]


def estimate_module(widths: list[float]) -> float:
    """Smallest-width-based estimate, refined by the mean of widths close to it."""
    m = min(widths)
    near = [w for w in widths if w < m * 1.5]
    return sum(near) / len(near)


def render(modules: list[int]) -> str:
    return "".join(("#" if i % 2 == 0 else ".") * n for i, n in enumerate(modules))


if __name__ == "__main__":
    scan = [2.1, 1.9, 4.2, 2.0, 6.1, 1.8]
    m = estimate_module(scan)
    mods = to_modules(scan, m)
    assert mods == [1, 1, 2, 1, 3, 1], mods
    print(f"module={m:.2f}px", mods, render(mods))
