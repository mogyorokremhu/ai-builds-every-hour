"""Arm squeeze rate needed to hold steady bag pressure while the bag leaks."""


def squeeze_rate(leak_per_s: float, bag_volume_l: float = 4.0, drone_use_l_s: float = 0.05) -> float:
    """Litres per second the arm must displace to cancel leak and reed air use."""
    return bag_volume_l * leak_per_s + drone_use_l_s


def squeezes_per_minute(rate_l_s: float, stroke_l: float = 0.4) -> float:
    return 60 * rate_l_s / stroke_l


if __name__ == "__main__":
    for leak in (0.0, 0.002, 0.01, 0.03):
        r = squeeze_rate(leak)
        print(f"leak {leak:.3f}/s -> {r:.3f} L/s, {squeezes_per_minute(r):5.1f} squeezes/min")
