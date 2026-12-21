"""Rope strand twist: how much length the twist consumes (take-up) for a laid rope."""
import math


def helix_length(rope_length: float, diameter: float, turns_per_unit: float) -> float:
    """Length of one strand following a helix of the given pitch around a rope of `diameter`."""
    circumference = math.pi * diameter
    per_unit = math.sqrt(1 + (circumference * turns_per_unit) ** 2)
    return rope_length * per_unit


def takeup(rope_length: float, diameter: float, turns_per_unit: float) -> float:
    """Fraction of strand length lost when the strand is laid into rope."""
    return 1 - rope_length / helix_length(rope_length, diameter, turns_per_unit)


if __name__ == "__main__":
    for tpu in (0.5, 1.0, 1.5):
        print(f"{tpu} turns/cm on 1 cm rope: take-up {takeup(100, 1.0, tpu):.1%}")
