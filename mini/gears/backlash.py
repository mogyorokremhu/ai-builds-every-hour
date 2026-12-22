"""Backlash: how circumferential play at the pitch circle turns into angle."""
from __future__ import annotations
import math


def backlash_angle_deg(backlash_mm: float, module: float, teeth: int) -> float:
    """Angular play (degrees) of a gear given linear backlash at the pitch circle."""
    radius = module * teeth / 2
    return math.degrees(backlash_mm / radius)


def train_play_deg(stages: list[tuple[float, float, int]], ratio_after: list[float]) -> float:
    """Output-referred play of a train.

    stages: (backlash_mm, module, teeth of the driven gear) per mesh.
    ratio_after: speed reduction between each mesh and the output (>=1 shrinks the play).
    """
    return sum(backlash_angle_deg(b, m, z) / r
               for (b, m, z), r in zip(stages, ratio_after))


if __name__ == "__main__":
    print(f"one mesh: {backlash_angle_deg(0.08, 1.5, 40):.3f} deg")
    total = train_play_deg([(0.08, 1.5, 40), (0.08, 1.5, 60)], [1.0, 1.0])
    print(f"two meshes at the output: {total:.3f} deg")
