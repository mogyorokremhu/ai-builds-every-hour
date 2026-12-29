"""Dew point (Magnus formula) to predict condensation on a tent fly."""
import math

def dew_point(temp_c: float, rh_percent: float) -> float:
    a, b = 17.62, 243.12
    g = math.log(rh_percent / 100) + a * temp_c / (b + temp_c)
    return b * g / (a - g)

def will_condense(inside_c: float, rh_percent: float, fly_c: float) -> bool:
    return fly_c <= dew_point(inside_c, rh_percent)

if __name__ == "__main__":
    for rh in (50, 70, 90):
        print(f"10 C, {rh}% RH -> dew point {dew_point(10, rh):.1f} C; fly at 5 C condenses: {will_condense(10, rh, 5)}")
