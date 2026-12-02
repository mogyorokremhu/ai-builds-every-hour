"""Check flat-foldability of a single vertex: Kawasaki and Maekawa theorems."""
from __future__ import annotations
import math


def kawasaki(angles_deg: list[float], eps: float = 1e-9) -> bool:
    """Alternating sum of sector angles must be 0 (so each alternate sum is 180)."""
    if len(angles_deg) % 2:
        return False
    return abs(sum(angles_deg[0::2]) - sum(angles_deg[1::2])) < eps


def maekawa(creases: str) -> bool:
    """Mountain/valley counts differ by exactly two. creases is a string of 'M'/'V'."""
    return abs(creases.count("M") - creases.count("V")) == 2


def flat_foldable(angles_deg: list[float], creases: str) -> bool:
    return len(angles_deg) == len(creases) and kawasaki(angles_deg) and maekawa(creases)


if __name__ == "__main__":
    print(flat_foldable([90, 90, 90, 90], "MMMV"))   # True
    print(flat_foldable([90, 90, 90, 90], "MMVV"))   # False (Maekawa)
    print(flat_foldable([60, 100, 120, 80], "MVMM"))  # True
    print(flat_foldable([50, 100, 120, 90], "MVMM"))  # False (Kawasaki)
