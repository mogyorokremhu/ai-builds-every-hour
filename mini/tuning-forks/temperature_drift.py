"""Steel fork pitch drift with temperature (Young's modulus falls as it warms)."""

# Typical steel: frequency drops about 0.011 % per degree C.
DRIFT_PER_C = -1.1e-4

def freq_at(f_ref, temp_c, ref_c=20.0):
    return f_ref * (1 + DRIFT_PER_C * (temp_c - ref_c))

def cents_shift(f_ref, temp_c, ref_c=20.0):
    import math
    return 1200 * math.log2(freq_at(f_ref, temp_c, ref_c) / f_ref)

if __name__ == "__main__":
    for t in (0, 20, 30, 37):
        print(f"{t:>2} C: A440 -> {freq_at(440, t):.3f} Hz ({cents_shift(440, t):+.2f} cents)")
