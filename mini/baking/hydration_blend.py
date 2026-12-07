"""Blend flours of different hydration/absorption: find water for a target hydration.

Usage: python hydration_blend.py
"""
FLOURS = {"white": (500, 0.00), "whole wheat": (300, 0.08), "rye": (200, 0.05)}
TARGET = 0.72  # target hydration (water / total flour)


def water_needed(flours: dict, target: float) -> float:
    """Each flour is (grams, extra absorption); thirsty flours need more water."""
    total = sum(g for g, _ in flours.values())
    return sum(g * (target + extra) for g, extra in flours.values()), total


if __name__ == "__main__":
    water, total = water_needed(FLOURS, TARGET)
    print(f"flour {total} g, water {water:.0f} g, effective hydration {water / total:.1%}")
