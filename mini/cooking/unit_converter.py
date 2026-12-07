"""Kitchen unit converter: volume and weight (US customary and metric).

Usage: python unit_converter.py 2 cup ml
"""
import sys

VOLUME_ML = {"tsp": 4.92892, "tbsp": 14.7868, "floz": 29.5735, "cup": 236.588,
             "pint": 473.176, "quart": 946.353, "ml": 1.0, "l": 1000.0}
WEIGHT_G = {"oz": 28.3495, "lb": 453.592, "g": 1.0, "kg": 1000.0}


def convert(value: float, src: str, dst: str) -> float:
    for table in (VOLUME_ML, WEIGHT_G):
        if src in table and dst in table:
            return value * table[src] / table[dst]
    raise ValueError(f"cannot convert {src} to {dst}")


if __name__ == "__main__":
    if len(sys.argv) == 4:
        print(f"{convert(float(sys.argv[1]), sys.argv[2], sys.argv[3]):.2f} {sys.argv[3]}")
    else:
        for v, s, d in [(2, "cup", "ml"), (1, "lb", "g"), (3, "tbsp", "tsp"), (1, "l", "quart")]:
            print(f"{v} {s} = {convert(v, s, d):.2f} {d}")
