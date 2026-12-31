"""Gust factor: peak gust speed from mean speed and turbulence intensity."""


def gust_speed(mean: float, turbulence_intensity: float, peak_factor: float = 3.0) -> float:
    return mean * (1 + peak_factor * turbulence_intensity)


def survives(mean: float, ti: float, survival_speed: float = 59.5) -> bool:
    """IEC class I survival wind speed is 50 m/s 10-min mean; gust limit here is a 3-s 59.5 m/s."""
    return gust_speed(mean, ti) <= survival_speed


if __name__ == "__main__":
    for m, ti in ((10, 0.12), (25, 0.16), (40, 0.14)):
        print(f"mean {m} m/s, TI {ti:.2f}: gust {gust_speed(m, ti):.1f} m/s, survives {survives(m, ti)}")
    assert gust_speed(10, 0) == 10
    assert survives(40, 0.1) and not survives(50, 0.2)
    print("ok")
