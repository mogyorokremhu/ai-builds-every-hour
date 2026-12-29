"""Aqueduct trough load: weight of water per metre and the total load on each pier."""
from __future__ import annotations

G = 9.81


def water_load_per_m(width: float, depth: float, density: float = 1000.0) -> float:
    """Newtons per metre of trough length (a floating barge adds no extra weight)."""
    return width * depth * density * G


def pier_load(span: float, width: float, depth: float, trough_per_m: float = 40_000.0) -> float:
    """Newtons carried by one pier supporting half a span either side."""
    return span * (water_load_per_m(width, depth) + trough_per_m)


def main() -> None:
    for span in (10, 15, 20):
        print(f"span {span:>2} m: {pier_load(span, 5.0, 1.8) / 1000:7.0f} kN per pier")


if __name__ == "__main__":
    main()
