"""Bulk-ferment rise: temperature-adjusted time to reach a target volume increase."""
import math


def rise_minutes(temp_c: float, start_ml: float, target_ml: float, base_doubling_min: float = 240) -> float:
    """Minutes to grow from start to target. Doubling takes `base_doubling_min` at 24 C,
    and each +8 C roughly halves it (Q10-style)."""
    if start_ml <= 0 or target_ml < start_ml:
        raise ValueError("need 0 < start <= target")
    doubling = base_doubling_min * 2 ** ((24 - temp_c) / 8)
    return doubling * math.log2(target_ml / start_ml)


if __name__ == "__main__":
    assert abs(rise_minutes(24, 500, 1000) - 240) < 1e-9
    assert abs(rise_minutes(32, 500, 1000) - 120) < 1e-9
    assert rise_minutes(20, 500, 750) < rise_minutes(20, 500, 1000)
    assert rise_minutes(500, 1, 1) == 0
    print("24 C, +50%:", round(rise_minutes(24, 500, 750)), "min")
