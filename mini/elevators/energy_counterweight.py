"""Energy to lift a car with a counterweight sized at car + fraction of rated load."""
from __future__ import annotations

G = 9.81


def lift_energy_kj(car_kg: float, load_kg: float, height_m: float, balance: float = 0.45) -> float:
    """Net work (kJ) raising the car with a counterweight = car + balance*rated load (load = rated load)."""
    counter = car_kg + balance * load_kg
    return max(0.0, (car_kg + load_kg - counter) * G * height_m) / 1000


if __name__ == "__main__":
    for load in (0, 400, 800):
        print(f"load {load:3d} kg over 30 m: {lift_energy_kj(1000, load, 30) if load else 0:.1f} kJ")
