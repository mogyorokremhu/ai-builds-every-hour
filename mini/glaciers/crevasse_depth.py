"""Nye's crevasse depth: how deep a dry crevasse opens under longitudinal tension."""
RHO, G = 917.0, 9.81


def depth(tension_kpa: float) -> float:
    """Dry crevasse depth in metres: d = tension / (rho * g)."""
    return tension_kpa * 1000 / (RHO * G)


def water_filled(d_dry: float, fill: float) -> float:
    """Crude estimate: meltwater fill (0..1) deepens a crevasse, reaching the bed near full."""
    return d_dry * (1 + 4 * fill * fill)


if __name__ == "__main__":
    print("tension kPa | dry depth m | 50% water | full water")
    for t in (50, 100, 150, 200, 250):
        d = depth(t)
        print(f"{t:11d} | {d:11.1f} | {water_filled(d, .5):9.1f} | {water_filled(d, 1):10.1f}")
    print()
    for t in (50, 150, 250):
        print(f"{t:3d} kPa " + "V" * int(depth(t) / 2))
