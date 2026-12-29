"""Ring-down of a struck fork: amplitude decays exponentially with quality factor Q."""
import math

def decay_tau(f_hz, q):
    """Amplitude time constant tau = Q / (pi f)."""
    return q / (math.pi * f_hz)

def time_to_fraction(f_hz, q, fraction):
    """Seconds until amplitude falls to `fraction` of its start."""
    return -decay_tau(f_hz, q) * math.log(fraction)

if __name__ == "__main__":
    for q in (1000, 5000, 20000):
        print(f"Q={q}: audible (1%) for {time_to_fraction(440, q, 0.01):.1f} s")
