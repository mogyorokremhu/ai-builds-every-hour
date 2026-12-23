"""Convert between slope percent grade and degrees, with a piste colour guess."""
import math


def grade_to_deg(percent: float) -> float:
    return math.degrees(math.atan(percent / 100))


def piste_colour(percent: float) -> str:
    if percent < 25:
        return "green"
    if percent < 40:
        return "blue"
    if percent < 60:
        return "red"
    return "black"


if __name__ == "__main__":
    for p in (10, 30, 50, 80):
        print(f"{p:3d}% = {grade_to_deg(p):4.1f} deg  {piste_colour(p)}")
