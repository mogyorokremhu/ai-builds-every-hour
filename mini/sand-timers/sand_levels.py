"""Simulate the top/bottom sand levels of an hourglass and print an ASCII readout."""
from flow_time import empty_time


def levels(total_g: float, orifice_d_m: float, t_s: float) -> tuple[float, float]:
    """Return (top_g, bottom_g) after t seconds."""
    done = min(t_s / empty_time(total_g / 1000, orifice_d_m), 1.0)
    return total_g * (1 - done), total_g * done


if __name__ == "__main__":
    total = 100.0
    for t in range(0, 301, 60):
        top, bot = levels(total, 0.0035, t)
        print(f"t={t:>3}s top {'#' * int(top / 5):<20} bottom {'#' * int(bot / 5)}")
