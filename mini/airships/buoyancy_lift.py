"""Lift of a lifting gas: net buoyant force per cubic metre and gross lift of an envelope."""
G = 9.80665
R = 8.314462618
MOLAR = {"hydrogen": 2.016e-3, "helium": 4.0026e-3, "air": 28.9647e-3, "hot_air_100C": None}


def air_density(pressure_pa: float = 101325.0, temp_k: float = 288.15) -> float:
    return pressure_pa * MOLAR["air"] / (R * temp_k)


def gas_density(gas: str, pressure_pa: float = 101325.0, temp_k: float = 288.15) -> float:
    m = MOLAR[gas]
    if m is None:
        raise ValueError("use hot-air helper for heated air")
    return pressure_pa * m / (R * temp_k)


def lift_per_m3(gas: str, pressure_pa: float = 101325.0, temp_k: float = 288.15) -> float:
    """Net lift in kg per m^3 (air density minus gas density)."""
    return air_density(pressure_pa, temp_k) - gas_density(gas, pressure_pa, temp_k)


def gross_lift_kg(volume_m3: float, gas: str, **kw) -> float:
    return volume_m3 * lift_per_m3(gas, **kw)


if __name__ == "__main__":
    for gas in ("hydrogen", "helium"):
        print(f"{gas:9s} {lift_per_m3(gas):.3f} kg/m3")
    print("Hindenburg-ish 200000 m3 of hydrogen:", round(gross_lift_kg(200_000, "hydrogen") / 1000, 1), "t")
