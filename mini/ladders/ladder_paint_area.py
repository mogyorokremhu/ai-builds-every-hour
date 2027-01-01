"""Paint or varnish needed for a wooden ladder (rails + rungs)."""
import math


def ladder_area_m2(length_m: float, rail_w_m: float = 0.065, rail_t_m: float = 0.03,
                   rungs: int = 12, rung_d_m: float = 0.03, width_m: float = 0.4) -> float:
    rails = 2 * length_m * 2 * (rail_w_m + rail_t_m)
    rung_area = rungs * math.pi * rung_d_m * width_m
    return rails + rung_area


def litres(area_m2: float, coats: int = 2, coverage_m2_per_l: float = 10.0) -> float:
    return area_m2 * coats / coverage_m2_per_l


if __name__ == "__main__":
    for length in (2.0, 3.0, 4.5):
        a = ladder_area_m2(length, rungs=int(length * 4))
        print(f"{length} m ladder: {a:.2f} m2, {litres(a):.2f} L for 2 coats")
