"""Annual energy of a turbine from a Weibull wind-speed distribution."""
import math
import random


def weibull_pdf(v: float, k: float = 2.0, c: float = 7.0) -> float:
    """Probability density of wind speed v (m/s)."""
    return (k / c) * (v / c) ** (k - 1) * math.exp(-((v / c) ** k))


def power_curve(v: float, rated_kw: float = 2000, cut_in: float = 3, rated_v: float = 12, cut_out: float = 25) -> float:
    """Simple turbine curve: cubic ramp to rated power, flat, then shutdown."""
    if v < cut_in or v >= cut_out:
        return 0.0
    if v >= rated_v:
        return rated_kw
    return rated_kw * (v ** 3 - cut_in ** 3) / (rated_v ** 3 - cut_in ** 3)


def annual_mwh(k: float = 2.0, c: float = 7.0) -> float:
    """Integrate power * pdf over 0..30 m/s for 8760 hours."""
    step = 0.05
    mean_kw = sum(power_curve(i * step) * weibull_pdf(i * step, k, c) * step for i in range(1, 600))
    return mean_kw * 8760 / 1000


if __name__ == "__main__":
    print(f"Expected output: {annual_mwh():.0f} MWh/year")
    rng = random.Random(1)
    sample = [rng.weibullvariate(7.0, 2.0) for _ in range(20000)]
    print(f"Monte Carlo mean power: {sum(map(power_curve, sample)) / len(sample) * 8.76:.0f} MWh/year")
