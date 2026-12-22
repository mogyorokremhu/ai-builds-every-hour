"""Check a blowpipe non-return valve by timing how fast a full bag deflates."""


def leak_rate(start_kpa: float, end_kpa: float, seconds: float) -> float:
    """Average pressure loss in kPa per second."""
    if seconds <= 0:
        raise ValueError("seconds must be positive")
    return (start_kpa - end_kpa) / seconds


def verdict(rate: float) -> str:
    if rate < 0.05:
        return "valve seals well"
    if rate < 0.2:
        return "slight leak: check the flap and wax the seat"
    return "serious leak: replace the valve flap"


if __name__ == "__main__":
    for end in (3.9, 3.5, 2.0):
        r = leak_rate(4.0, end, 10)
        print(f"4.0 -> {end} kPa in 10 s: {r:.3f} kPa/s, {verdict(r)}")
