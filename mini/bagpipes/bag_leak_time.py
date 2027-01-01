"""How long a full bag lasts without blowing, from leak area and starting pressure."""
import math


def leak_flow(pressure_pa: float, area_mm2: float, cd: float = 0.6, rho: float = 1.2) -> float:
    """Volume flow (L/s) through a leak of `area_mm2` at gauge pressure."""
    return cd * area_mm2 * 1e-6 * math.sqrt(2 * max(pressure_pa, 0) / rho) * 1000


def seconds_to_drop(volume_l: float = 3.0, start_pa: float = 3000.0, end_pa: float = 1500.0,
                    area_mm2: float = 2.0, dt: float = 0.01) -> float:
    """Simulate isothermal bag deflation; seconds until pressure falls to `end_pa`."""
    p, v0, t = start_pa, volume_l, 0.0
    n = p * v0  # pressure * (effective air volume) held constant-ish
    while p > end_pa and t < 3600:
        v_lost = leak_flow(p, area_mm2) * dt
        n -= p * v_lost
        p = n / v0
        t += dt
    return t


if __name__ == "__main__":
    for a in (0.5, 1, 2, 5):
        print(f"leak {a} mm2: {seconds_to_drop(area_mm2=a):.1f} s to halve pressure")
