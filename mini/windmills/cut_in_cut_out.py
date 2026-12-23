"""A simple turbine power curve with cut-in, rated and cut-out speeds."""


def power_output(v: float, rated_kw: float = 3000, cut_in: float = 3.0,
                 rated_v: float = 12.0, cut_out: float = 25.0) -> float:
    """kW produced at wind speed v: cubic ramp, flat at rated, zero past cut-out."""
    if v < cut_in or v >= cut_out:
        return 0.0
    if v >= rated_v:
        return rated_kw
    return rated_kw * (v ** 3 - cut_in ** 3) / (rated_v ** 3 - cut_in ** 3)


if __name__ == "__main__":
    for v in (2, 3, 6, 9, 12, 20, 25, 30):
        print(f"{v:>2} m/s -> {power_output(v):7.1f} kW")
