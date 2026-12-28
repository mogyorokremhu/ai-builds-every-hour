"""Hemp tuning thread: how much pitch moves per turn of thread on a drone tuning pin."""


def pitch_cents_per_mm(drone_len_mm: float, freq_hz: float) -> float:
    """Open-pipe-like toy model: f ~ 1/L so cents per mm = 1200/ln2 / L."""
    return 1731.234 / drone_len_mm


def slide_needed_mm(drone_len_mm: float, cents_flat: float) -> float:
    """Millimetres to push the tuning pin in to raise pitch by `cents_flat`."""
    return cents_flat / pitch_cents_per_mm(drone_len_mm, 0)


if __name__ == "__main__":
    for flat in (5, 10, 20):
        print(f"{flat} cents flat on a 600 mm section: slide {slide_needed_mm(600, flat):.2f} mm")
