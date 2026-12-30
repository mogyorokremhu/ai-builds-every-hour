"""Rule-of-thumb anvil mass: the anvil should weigh about 50x the hammer head."""


def anvil_mass_kg(hammer_kg: float, ratio: float = 50.0) -> float:
    """Recommended anvil mass for a given hammer."""
    return hammer_kg * ratio


def rebound_fraction(anvil_kg: float, work_kg: float) -> float:
    """Energy kept by the work (not absorbed by anvil motion) in a simple two-body model."""
    return anvil_kg / (anvil_kg + work_kg)


if __name__ == "__main__":
    for h in (1.0, 1.4, 2.0):
        a = anvil_mass_kg(h)
        print(f"{h} kg hammer -> {a:.0f} kg anvil, {rebound_fraction(a, 2) * 100:.1f}% energy into work")
