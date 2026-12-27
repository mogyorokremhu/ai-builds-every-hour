"""Seed tray planner: trays and compost needed for a number of cells.

Usage: python seed_tray_planner.py [plants] [cells_per_tray] [litres_per_tray]
"""
import math
import sys


def plan(plants: int, cells: int = 40, litres: float = 3.0, spare: float = 0.15) -> tuple[int, float]:
    """Return (trays, litres of compost) including a spare fraction for losses."""
    if plants <= 0 or cells <= 0:
        raise ValueError("plants and cells must be positive")
    trays = math.ceil(plants * (1 + spare) / cells)
    return trays, trays * litres


def main(argv: list[str]) -> None:
    a = [float(x) for x in argv]
    trays, litres = plan(int(a[0]) if a else 120, int(a[1]) if len(a) > 1 else 40, a[2] if len(a) > 2 else 3.0)
    print(f"{trays} trays, {litres:g} L compost")


if __name__ == "__main__":
    main(sys.argv[1:])
