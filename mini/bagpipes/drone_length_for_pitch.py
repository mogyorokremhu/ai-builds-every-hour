"""Open-pipe drone length for a target pitch (speed of sound varies with temperature)."""


def speed_of_sound(temp_c: float) -> float:
    return 331.3 + 0.606 * temp_c


def length_for(freq_hz: float, temp_c: float = 20.0, end_correction_m: float = 0.0) -> float:
    """Effective air-column length in metres for a pipe sounding `freq_hz` as a closed-reed (quarter-wave) tube."""
    return speed_of_sound(temp_c) / (4 * freq_hz) - end_correction_m


if __name__ == "__main__":
    for name, f in (("bass", 110.0), ("tenor", 220.0)):
        print(f"{name}: {length_for(f) * 100:.1f} cm at 20 C, {length_for(f, 5) * 100:.1f} cm at 5 C")
