"""Lifeboat capacity from cubic volume (SOLAS-style rule of thumb: 0.283 m^3 per person)."""
M3_PER_PERSON = 0.283  # about 10 cubic feet per person

def capacity(length_m: float, beam_m: float, depth_m: float, block_coeff: float = 0.65) -> int:
    """Persons carried, using volume ~ L*B*D*Cb (Cb is the hull's fullness)."""
    if min(length_m, beam_m, depth_m) <= 0:
        raise ValueError("dimensions must be positive")
    return int(length_m * beam_m * depth_m * block_coeff / M3_PER_PERSON)

def weight_limit_kg(persons: int, kg_each: float = 75.0, gear_kg: float = 120.0) -> float:
    """Loaded weight the davits must lift."""
    return persons * kg_each + gear_kg

if __name__ == "__main__":
    n = capacity(8.0, 2.6, 1.1)
    print(f"8.0 x 2.6 x 1.1 m boat carries {n} people, loaded {weight_limit_kg(n):.0f} kg + hull")
