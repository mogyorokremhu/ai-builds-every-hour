"""Spur gear geometry from module and tooth count (ISO-style module system)."""
from __future__ import annotations
from dataclasses import dataclass


@dataclass
class Gear:
    module: float  # mm of pitch diameter per tooth
    teeth: int

    @property
    def pitch_diameter(self) -> float: return self.module * self.teeth
    @property
    def addendum_diameter(self) -> float: return self.module * (self.teeth + 2)
    @property
    def root_diameter(self) -> float: return self.module * (self.teeth - 2.5)
    @property
    def circular_pitch(self) -> float: return 3.141592653589793 * self.module


def center_distance(a: Gear, b: Gear) -> float:
    """Centre distance for two meshing gears (they must share a module)."""
    if a.module != b.module:
        raise ValueError("gears must share a module to mesh")
    return (a.pitch_diameter + b.pitch_diameter) / 2


if __name__ == "__main__":
    a, b = Gear(2, 18), Gear(2, 45)
    print(f"pitch {a.pitch_diameter} / {b.pitch_diameter} mm, centre distance {center_distance(a, b)} mm")
    print(f"gear A outer {a.addendum_diameter} mm, root {a.root_diameter} mm")
