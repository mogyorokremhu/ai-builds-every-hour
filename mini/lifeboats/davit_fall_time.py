"""Time for a lifeboat to descend from its davits on a gravity-controlled lowering run."""
import math

def free_fall_time(height_m: float) -> float:
    """Ideal drop time with no brake (lower bound)."""
    if height_m <= 0:
        raise ValueError("height must be positive")
    return math.sqrt(2 * height_m / 9.81)

def governed_time(height_m: float, max_speed_ms: float = 1.3, accel_ms2: float = 0.5) -> float:
    """Accelerate gently, then hold the centrifugal brake's governed speed (SOLAS-style 1.0-1.3 m/s)."""
    if height_m <= 0 or max_speed_ms <= 0 or accel_ms2 <= 0:
        raise ValueError("inputs must be positive")
    d_acc = max_speed_ms ** 2 / (2 * accel_ms2)
    if height_m <= d_acc:
        return math.sqrt(2 * height_m / accel_ms2)
    return max_speed_ms / accel_ms2 + (height_m - d_acc) / max_speed_ms

if __name__ == "__main__":
    for h in (5, 15, 30):
        print(f"{h:>2} m drop: free fall {free_fall_time(h):.1f} s, governed {governed_time(h):.1f} s")
