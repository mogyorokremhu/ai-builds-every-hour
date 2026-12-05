"""Small table of prime knots with classical invariants.

Usage: python knot_table.py [crossings]
"""
import sys

# name: (crossing number, unknotting number, determinant, alternating)
KNOTS = {
    "3_1": (3, 1, 3, True),
    "4_1": (4, 1, 5, True),
    "5_1": (5, 2, 5, True),
    "5_2": (5, 1, 7, True),
    "6_1": (6, 1, 9, True),
    "6_2": (6, 1, 11, True),
    "6_3": (6, 1, 13, True),
    "7_1": (7, 3, 7, True),
}


def table(max_cross: int | None = None) -> str:
    rows = ["knot  cross  unknot  det  alt"]
    for name, (c, u, d, alt) in KNOTS.items():
        if max_cross is None or c <= max_cross:
            rows.append(f"{name:<5} {c:>5} {u:>7} {d:>4}  {'yes' if alt else 'no'}")
    return "\n".join(rows)


if __name__ == "__main__":
    print(table(int(sys.argv[1]) if len(sys.argv) > 1 else None))
