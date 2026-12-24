"""Rough ice crystal size growth during storage (Ostwald ripening, cube-law), by storage temperature."""


def crystal_size(d0_um: float, days: float, temp_c: float, rate_at_minus18: float = 0.15) -> float:
    """Mean crystal diameter in micrometres: d^3 = d0^3 + k*t, k doubling per +3 C above -18 C."""
    k = rate_at_minus18 * 1000 * 2 ** ((temp_c + 18) / 3)
    return (d0_um ** 3 + k * days) ** (1 / 3)


if __name__ == "__main__":
    for t in (-25, -18, -12):
        print(f"{t:4d} C after 30 days: {crystal_size(40, 30, t):5.1f} um")
