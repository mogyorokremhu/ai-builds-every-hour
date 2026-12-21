"""Ropewalk planner: how long a walk is needed and how many yarns a rope needs."""
import math


def yarns_needed(rope_diameter_mm: float, yarn_diameter_mm: float = 2.0, packing: float = 0.7) -> int:
    """Number of yarns whose combined area fills `packing` of the rope's cross-section."""
    rope_area = math.pi * (rope_diameter_mm / 2) ** 2
    yarn_area = math.pi * (yarn_diameter_mm / 2) ** 2
    return math.ceil(rope_area * packing / yarn_area)


def walk_length(rope_length_m: float, takeup: float = 0.25) -> float:
    """Ropewalk length: strands must start longer than the finished rope by the take-up."""
    return rope_length_m / (1 - takeup)


def yarns_per_strand(total: int, strands: int = 3) -> int:
    return math.ceil(total / strands)


if __name__ == "__main__":
    n = yarns_needed(20)
    print(f"20 mm rope: {n} yarns ({yarns_per_strand(n)} per strand)")
    print(f"100 m rope needs a {walk_length(100):.0f} m walk")
