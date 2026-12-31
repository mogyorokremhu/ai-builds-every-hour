"""Nylon rode stretch under load: elongation percent from load fraction of breaking strength."""


def stretch_percent(load_fraction: float) -> float:
    """Approximate nylon curve: ~4% at 10% load, ~15% at 50%, ~30% near 80%."""
    pts = [(0.0, 0.0), (0.1, 4.0), (0.5, 15.0), (0.8, 30.0)]
    f = max(0.0, min(load_fraction, 0.8))
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if f <= x1:
            return y0 + (y1 - y0) * (f - x0) / (x1 - x0)
    return pts[-1][1]


def main() -> None:
    for f in (0.05, 0.1, 0.3, 0.5, 0.8):
        print(f"{f*100:3.0f}% load -> {stretch_percent(f):5.1f}% stretch")


if __name__ == "__main__":
    main()
