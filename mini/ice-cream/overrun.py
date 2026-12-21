"""Overrun: the air whipped into ice cream, and what it does to volume and weight."""


def overrun_pct(mix_volume: float, ice_cream_volume: float) -> float:
    """Overrun percent = (volume gained) / (mix volume) * 100."""
    return (ice_cream_volume - mix_volume) / mix_volume * 100


def final_volume(mix_volume: float, overrun: float) -> float:
    return mix_volume * (1 + overrun / 100)


def density(mix_density: float, overrun: float) -> float:
    return mix_density / (1 + overrun / 100)


if __name__ == "__main__":
    for o in (0, 30, 60, 100):
        print(f"{o:3d}% overrun: 1 L mix -> {final_volume(1, o):.2f} L, {density(1.08, o):.3f} kg/L")
    print(f"measured: {overrun_pct(1.0, 1.7):.0f}% overrun")
