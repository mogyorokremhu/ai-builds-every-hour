"""Light/nutrient balance: spot which side of the Liebig balance is likely to grow algae."""


def nutrient_ratio(no3_ppm: float, po4_ppm: float) -> float:
    """Redfield-style NO3:PO4 ratio (target roughly 10-20)."""
    return float("inf") if po4_ppm == 0 else no3_ppm / po4_ppm


def light_score(par: float, co2_ppm: float) -> float:
    """PAR per ppm of CO2; high values mean light outruns carbon."""
    return par / max(co2_ppm, 1)


def diagnose(par: float, co2_ppm: float, no3_ppm: float, po4_ppm: float) -> list[str]:
    notes = []
    ratio = nutrient_ratio(no3_ppm, po4_ppm)
    if ratio < 5:
        notes.append("nitrate low vs phosphate: cyanobacteria risk")
    elif ratio > 40:
        notes.append("phosphate low vs nitrate: green spot algae risk")
    if light_score(par, co2_ppm) > 3:
        notes.append("light exceeds CO2: lower intensity or raise CO2")
    return notes or ["balanced"]


if __name__ == "__main__":
    for case in [(80, 20, 15, 1.0), (120, 15, 2, 1.0), (40, 25, 30, 0.4)]:
        print(case, "->", "; ".join(diagnose(*case)))
