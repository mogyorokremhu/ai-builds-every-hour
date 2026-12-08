"""Tsiolkovsky rocket equation: delta-v, propellant needed, and a multi-stage comparison."""
import math

G0 = 9.80665


def delta_v(isp: float, m0: float, mf: float) -> float:
    return isp * G0 * math.log(m0 / mf)


def propellant_for(isp: float, dv: float, mf: float) -> float:
    """Propellant mass needed to give final mass `mf` a delta-v of `dv`."""
    return mf * (math.exp(dv / (isp * G0)) - 1)


def staged_delta_v(stages):
    """stages: list of (isp, dry_mass, propellant); each stage carries everything above it."""
    mass_above = 0.0
    dv = 0.0
    for isp, dry, prop in reversed(stages):
        m0 = mass_above + dry + prop
        mf = mass_above + dry
        dv += delta_v(isp, m0, mf)
        mass_above = m0
    return dv


if __name__ == "__main__":
    print("single stage 450 s, mass ratio 10:", round(delta_v(450, 10, 1)), "m/s")
    print("propellant for 3000 m/s with 1000 kg dry, Isp 320:", round(propellant_for(320, 3000, 1000)), "kg")
    two = [(300, 2000, 20000), (350, 500, 4000)]  # (Isp, dry, prop): lower stage first
    print("two-stage example:", round(staged_delta_v(two)), "m/s")
