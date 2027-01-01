"""How deep does the settled snow get at the bottom of a globe?

depth = flake_volume_total / (packing * base_area)."""
import math


def snow_depth(n_flakes: int, flake_radius_m: float, base_radius_m: float, packing: float = 0.6) -> float:
    vol = n_flakes * 4 / 3 * math.pi * flake_radius_m ** 3
    return vol / (packing * math.pi * base_radius_m ** 2)


if __name__ == "__main__":
    for n in (1000, 10000, 50000):
        print(f"{n:6d} flakes -> {snow_depth(n, 0.0005, 0.03) * 1000:.2f} mm")
    assert snow_depth(0, 0.001, 0.03) == 0
    assert snow_depth(2000, 0.0005, 0.03) > snow_depth(1000, 0.0005, 0.03)
    print("ok")
