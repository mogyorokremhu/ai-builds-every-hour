"""NTC thermistor temperature from resistance using the beta equation."""
import math


def temperature_c(r_ohm: float, r0: float = 10_000.0, t0_c: float = 25.0, beta: float = 3950.0) -> float:
    t0 = t0_c + 273.15
    inv_t = 1 / t0 + math.log(r_ohm / r0) / beta
    return 1 / inv_t - 273.15


if __name__ == "__main__":
    for r in (33_600, 10_000, 4_160, 1_800):
        print(f"{r:>6} ohm -> {temperature_c(r):6.1f} C")
