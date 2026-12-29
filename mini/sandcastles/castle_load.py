"""Pressure on the base of a sand tower and whether the sand below can carry it."""
G = 9.81

def base_pressure_kpa(height_m: float, density: float = 1600.0) -> float:
    return density * G * height_m / 1000

def max_safe_height(bearing_kpa: float, density: float = 1600.0) -> float:
    return bearing_kpa * 1000 / (density * G)

if __name__ == "__main__":
    p = base_pressure_kpa(0.5)
    assert abs(p - 7.848) < 1e-3
    print(f"0.5 m tower: {p:.2f} kPa; wet sand bearing 20 kPa allows {max_safe_height(20):.2f} m")
