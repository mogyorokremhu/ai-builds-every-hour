"""Fabric yardage estimator: how many metres of fabric for pattern pieces.

Usage: python fabric_yardage.py [fabric_width_cm]
Pieces are (name, width_cm, height_cm, copies); greedy shelf packing across the width.
"""
import sys

PIECES = [("front", 55, 70, 1), ("back", 55, 70, 1), ("sleeve", 40, 60, 2), ("collar", 30, 12, 2)]


def length_needed(pieces, fabric_width: float, seam_allow: float = 1.5) -> float:
    items = []
    for _, w, h, n in pieces:
        items += [(w + 2 * seam_allow, h + 2 * seam_allow)] * n
    items.sort(key=lambda it: -it[1])
    total, row_w, row_h = 0.0, 0.0, 0.0
    for w, h in items:
        if row_w + w > fabric_width and row_w > 0:
            total += row_h
            row_w, row_h = 0.0, 0.0
        row_w += w
        row_h = max(row_h, h)
    return total + row_h


if __name__ == "__main__":
    fw = float(sys.argv[1]) if len(sys.argv) > 1 else 140.0
    print(f"fabric width {fw:g} cm: need about {length_needed(PIECES, fw) / 100:.2f} m")
