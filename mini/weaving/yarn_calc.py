"""Warp/weft yarn requirement calculator for a woven piece."""
import argparse


def warp_yards(width_in: float, epi: float, length_in: float, take_up: float = 0.10,
               loom_waste_in: float = 27.0) -> float:
    """Total warp yarn in yards. EPI = ends per inch."""
    ends = round(width_in * epi)
    per_end = length_in * (1 + take_up) + loom_waste_in
    return ends * per_end / 36


def weft_yards(width_in: float, ppi: float, length_in: float, take_up: float = 0.10) -> float:
    """Total weft yarn in yards. PPI = picks per inch."""
    picks = round(length_in * ppi)
    per_pick = width_in * (1 + take_up)
    return picks * per_pick / 36


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--width", type=float, default=20)
    p.add_argument("--length", type=float, default=60)
    p.add_argument("--epi", type=float, default=12)
    p.add_argument("--ppi", type=float, default=10)
    a = p.parse_args()
    print(f"ends: {round(a.width * a.epi)}")
    print(f"warp: {warp_yards(a.width, a.epi, a.length):.0f} yd")
    print(f"weft: {weft_yards(a.width, a.ppi, a.length):.0f} yd")


if __name__ == "__main__":
    main()
