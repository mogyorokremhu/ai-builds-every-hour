"""Stopping distance on a bike: reaction distance plus braking, with a wet-rim friction penalty."""

def stopping_distance(speed_kmh, reaction_s=1.0, mu=0.6, grade=0.0):
    """Metres to stop. ``mu`` is tyre grip (≈0.3 wet), ``grade`` positive uphill."""
    v = speed_kmh / 3.6
    decel = 9.81 * (mu + grade)
    return v * reaction_s + v * v / (2 * decel)

if __name__ == "__main__":
    for v in (15, 25, 40):
        print(f"{v} km/h: dry {stopping_distance(v):5.1f} m, wet {stopping_distance(v, mu=0.3):5.1f} m, "
              f"downhill 8% wet {stopping_distance(v, mu=0.3, grade=-0.08):5.1f} m")
