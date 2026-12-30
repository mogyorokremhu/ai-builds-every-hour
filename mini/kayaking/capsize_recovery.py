"""Energy needed to roll a kayak back up: lift the centre of gravity by a rough righting-arm model."""
import math, sys

def roll_energy_j(mass_kg: float, kg_m: float, gm_m: float, heel_deg: float) -> float:
    """Work against a linear righting arm GZ = GM*sin(heel), integrated from 0 to heel."""
    h = math.radians(heel_deg)
    return mass_kg * 9.81 * gm_m * (1 - math.cos(h))

if __name__ == "__main__":
    for deg in (20, 45, 70, 90):
        print(f"heel {deg:>2} deg: {roll_energy_j(95, 0.25, 0.35, deg):6.1f} J")
