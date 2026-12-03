"""Stull (2011) wet-bulb temperature approximation from T (C) and RH (%)."""
import math


def wet_bulb(t: float, rh: float) -> float:
    return (t * math.atan(0.151977 * math.sqrt(rh + 8.313659))
            + math.atan(t + rh) - math.atan(rh - 1.676331)
            + 0.00391838 * rh ** 1.5 * math.atan(0.023101 * rh) - 4.686035)


if __name__ == "__main__":
    assert abs(wet_bulb(20, 50) - 13.7) < 0.2
    assert wet_bulb(30, 100) > 29.5
    assert wet_bulb(25, 30) < wet_bulb(25, 80)
    for t, rh in ((20, 50), (30, 70), (35, 40)):
        print(f"T={t} C RH={rh}% -> Tw={wet_bulb(t, rh):.1f} C")
