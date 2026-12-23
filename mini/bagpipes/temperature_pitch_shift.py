"""How much a bagpipe's pitch rises with warm breath/room temperature, in cents."""
import math


def cents_shift(temp_from_c: float, temp_to_c: float) -> float:
    """Pitch change in cents for a pipe whose tube resonance scales with the speed of sound."""
    c = lambda t: 331.3 + 0.606 * t
    return 1200 * math.log2(c(temp_to_c) / c(temp_from_c))


if __name__ == "__main__":
    for t in (5, 10, 15, 25, 30):
        print(f"20 C -> {t:2d} C: {cents_shift(20, t):+6.1f} cents")
