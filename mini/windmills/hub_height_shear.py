"""Wind speed at hub height from the power-law wind profile."""
import math


def speed_at_height(v_ref: float, h_ref: float, h: float, alpha: float = 1 / 7) -> float:
    """v(h) = v_ref * (h / h_ref) ** alpha."""
    return v_ref * (h / h_ref) ** alpha


def shear_exponent(v1: float, h1: float, v2: float, h2: float) -> float:
    """Estimate alpha from two measured speeds at two heights."""
    return math.log(v2 / v1) / math.log(h2 / h1)


if __name__ == "__main__":
    print(f"10 m/s at 10 m -> {speed_at_height(10, 10, 100):.2f} m/s at 100 m (alpha 1/7)")
    a = shear_exponent(5.0, 10, 6.2, 80)
    print(f"measured alpha: {a:.3f}")
    print(f"power gain going 80 -> 120 m: x{(speed_at_height(6.2, 80, 120, a) / 6.2) ** 3:.3f}")
