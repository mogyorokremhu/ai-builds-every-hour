"""Snow globe flakes settling in a viscous fluid: terminal velocity and settling time.

Stokes drag: v = 2 r^2 (rho_p - rho_f) g / (9 mu). Compares fluids for a globe of given height."""
G = 9.81


def terminal_velocity(radius_m: float, rho_particle: float, rho_fluid: float, viscosity: float) -> float:
    return 2 * radius_m ** 2 * (rho_particle - rho_fluid) * G / (9 * viscosity)


def settling_time(height_m: float, **kw: float) -> float:
    return height_m / terminal_velocity(**kw)


if __name__ == "__main__":
    fluids = {"water": (1000.0, 0.001), "glycerin mix": (1150.0, 0.05), "glycerin": (1260.0, 1.0)}
    for name, (rho, mu) in fluids.items():
        try:
            t = settling_time(0.08, radius_m=0.0005, rho_particle=1400.0, rho_fluid=rho, viscosity=mu)
            print(f"{name:13s} {t:9.1f} s to fall 8 cm")
        except ZeroDivisionError:
            print(name, "never settles")
    t_water = settling_time(0.08, radius_m=0.0005, rho_particle=1400.0, rho_fluid=1000.0, viscosity=0.001)
    t_mix = settling_time(0.08, radius_m=0.0005, rho_particle=1400.0, rho_fluid=1150.0, viscosity=0.05)
    assert t_mix > t_water * 10
    print("ok")
