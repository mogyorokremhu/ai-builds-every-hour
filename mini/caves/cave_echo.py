"""Estimate chamber size from the delay of a shout's echo."""
SPEED_OF_SOUND = 343.0  # m/s at ~20 C

def speed_of_sound(temp_c: float) -> float:
    return 331.3 + 0.606 * temp_c

def wall_distance(delay_s: float, temp_c: float = 10.0) -> float:
    """Distance to the reflecting wall for an echo heard delay_s after the shout."""
    return speed_of_sound(temp_c) * delay_s / 2

def reverb_volume(rt60_s: float, absorption_sabins: float) -> float:
    """Sabine: V = RT60 * A / 0.161 (m^3)."""
    return rt60_s * absorption_sabins / 0.161

if __name__ == "__main__":
    print(round(wall_distance(0.4, 8), 1), "m;", round(reverb_volume(2.5, 40)), "m3")
