"""Grey-scale colourfastness rating from before/after RGB samples of a dyed swatch."""
import math


def linear_weighted(rgb):
    """Gamma-linearise a colour and weight the channels by their visual importance."""
    return [((c / 255) ** 2.2) * w for c, w in zip(rgb, (0.30, 0.59, 0.11))]


def delta(before, after):
    """Rough perceptual colour difference between two RGB triples."""
    a, b = linear_weighted(before), linear_weighted(after)
    return math.sqrt(sum((x - y) ** 2 for x, y in zip(a, b))) * 100


def grey_scale_rating(before, after):
    """Return a 1 (severe change) .. 5 (no change) colourfastness grade."""
    d = delta(before, after)
    for limit, grade in ((1.0, 5), (3.0, 4), (7.0, 3), (14.0, 2)):
        if d < limit:
            return grade
    return 1


if __name__ == "__main__":
    tests = {"indigo, 10 washes": ((40, 60, 120), (52, 74, 128)),
             "madder, 10 washes": ((170, 60, 50), (168, 62, 52)),
             "weld, sunlight 100h": ((220, 190, 60), (205, 190, 105))}
    for name, (a, b) in tests.items():
        print(f"{name:22s} delta {delta(a, b):5.1f}  grade {grey_scale_rating(a, b)}")
