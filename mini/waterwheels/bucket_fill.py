"""How much water an overshot wheel carries: bucket count, volume and fill fraction."""
import math


def bucket_count(diameter_m: float, spacing_m: float = 0.3) -> int:
    """Buckets that fit around the rim at the given spacing."""
    return max(1, int(math.pi * diameter_m / spacing_m))


def carried_flow(bucket_volume_l: float, fill: float, diameter_m: float, rpm: float) -> float:
    """Water delivered per second (m^3/s) by buckets filled to `fill` (0-1)."""
    per_second = bucket_count(diameter_m) * rpm / 60.0
    return per_second * bucket_volume_l / 1000.0 * fill


if __name__ == "__main__":
    q = carried_flow(40, 0.6, 4.0, 5.0)
    print(f"buckets: {bucket_count(4.0)}, flow: {q:.3f} m3/s")
