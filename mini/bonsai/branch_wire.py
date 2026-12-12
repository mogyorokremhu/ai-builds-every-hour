"""Pick wire gauge for a branch diameter and compute wire length (about 1.33x branch length)."""
import sys

GAUGES = [(1.0, 1.0), (2.0, 1.5), (3.5, 2.0), (5.0, 2.5), (8.0, 3.0), (12.0, 4.0)]  # (max branch mm, wire mm)


def wire_for(branch_mm: float) -> float:
    for limit, wire in GAUGES:
        if branch_mm <= limit:
            return wire
    return GAUGES[-1][1]


def wire_length(branch_len_cm: float) -> float:
    return branch_len_cm * 1.33


if __name__ == "__main__":
    d = float(sys.argv[1]) if len(sys.argv) > 1 else 4.0
    n = float(sys.argv[2]) if len(sys.argv) > 2 else 30.0
    print(f"branch {d} mm x {n} cm -> {wire_for(d)} mm wire, cut {wire_length(n):.0f} cm")
