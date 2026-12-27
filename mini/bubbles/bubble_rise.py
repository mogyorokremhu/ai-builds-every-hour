"""Terminal rise speed of a small air bubble in water via Stokes' law: v = 2*g*r^2*rho/(9*mu) (r < ~0.05 mm)."""

def stokes_speed(radius_m: float, mu: float = 0.001, rho: float = 1000.0, g: float = 9.81) -> float:
    return 2 * g * radius_m ** 2 * rho / (9 * mu)

def rise_time(radius_m: float, depth_m: float) -> float:
    return depth_m / stokes_speed(radius_m)

if __name__ == "__main__":
    for um in (10, 20, 40, 50):
        print(f"r={um:3d} um  v={stokes_speed(um * 1e-6) * 1000:6.2f} mm/s  1 m rise: {rise_time(um * 1e-6, 1):8.0f} s")
    assert abs(stokes_speed(2e-5) / stokes_speed(1e-5) - 4) < 1e-9
    print("ok")
