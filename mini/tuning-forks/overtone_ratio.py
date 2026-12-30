"""Clamped-free bar overtones: why a struck fork's first overtone is ~6.27x the fundamental."""

# Roots of cos(x)cosh(x) = -1 give the mode constants of a cantilever.
ROOTS = (1.8751, 4.6941, 7.8548, 10.9955)

def overtone_ratios():
    return [(r / ROOTS[0]) ** 2 for r in ROOTS]

def overtone_freqs(fundamental):
    return [fundamental * r for r in overtone_ratios()]

if __name__ == "__main__":
    for i, f in enumerate(overtone_freqs(440), 1):
        print(f"mode {i}: {f:.1f} Hz")
