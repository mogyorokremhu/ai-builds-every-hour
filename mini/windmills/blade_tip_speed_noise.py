"""Rule-of-thumb aerodynamic noise: sound power level rises ~50 log10 of blade tip speed."""
import math


def noise_delta_db(tip_speed_a: float, tip_speed_b: float) -> float:
    """Change in sound power level (dB) going from tip speed a to b (m/s)."""
    return 50 * math.log10(tip_speed_b / tip_speed_a)


def max_tip_speed_for_limit(base_speed: float, db_reduction: float) -> float:
    """Tip speed needed to cut noise by db_reduction dB from base_speed."""
    return base_speed * 10 ** (-db_reduction / 50)


if __name__ == "__main__":
    for a, b in ((80, 70), (80, 60), (60, 80)):
        print(f"{a}->{b} m/s: {noise_delta_db(a, b):+.1f} dB")
    print(f"3 dB quieter from 80 m/s: {max_tip_speed_for_limit(80, 3):.1f} m/s")
    assert abs(noise_delta_db(100, 100)) < 1e-12
    assert noise_delta_db(80, 60) < 0 < noise_delta_db(60, 80)
    assert abs(max_tip_speed_for_limit(80, 0) - 80) < 1e-9
    print("ok")
