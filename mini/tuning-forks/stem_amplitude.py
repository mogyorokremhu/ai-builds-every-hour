"""Stem-contact loudness: toy model of a fork's tone decaying while its stem rings a table."""
import math

def amplitude(t, a0=1.0, q=3000.0, f=440.0):
    """Envelope a0 * exp(-pi f t / Q)."""
    return a0 * math.exp(-math.pi * f * t / q)

def time_to_fraction(fraction, q=3000.0, f=440.0):
    return -math.log(fraction) * q / (math.pi * f)

if __name__ == "__main__":
    print("amplitude after 2 s:", round(amplitude(2), 3))
    print("seconds to fall to 10%:", round(time_to_fraction(0.1), 2))
