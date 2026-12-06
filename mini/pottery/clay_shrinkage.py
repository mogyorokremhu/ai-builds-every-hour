"""Clay shrinkage: size to throw/roll so a piece ends at a desired fired size."""


def wet_size(fired_mm, drying=0.06, firing=0.07):
    """Total shrinkage compounds: fired = wet * (1-drying) * (1-firing)."""
    return fired_mm / ((1 - drying) * (1 - firing))


def total_shrinkage(drying=0.06, firing=0.07):
    return 1 - (1 - drying) * (1 - firing)


if __name__ == "__main__":
    print(f"Total shrinkage: {total_shrinkage() * 100:.1f}%")
    for target in (80, 100, 150, 250):
        print(f"fired {target:>4} mm -> make {wet_size(target):6.1f} mm wet")
