"""Net buoyant acceleration of a wax blob in lamp liquid at a given temperature."""
G = 9.81

def wax_density(temp_c: float, base: float = 920.0, expansion: float = 7e-4) -> float:
    """Wax density (kg/m^3) falls as it heats; reference 20 C."""
    return base * (1 - expansion * (temp_c - 20))

def net_acceleration(temp_c: float, liquid_density: float = 910.0) -> float:
    """Positive = rises, negative = sinks (m/s^2)."""
    rho = wax_density(temp_c)
    return G * (liquid_density - rho) / rho

if __name__ == "__main__":
    for t in (20, 40, 60, 80):
        print(f"{t:3d} C  a = {net_acceleration(t):+.3f} m/s^2")
