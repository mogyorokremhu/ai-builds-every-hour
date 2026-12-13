"""Scoville heat units to a pepper heat band, and dilution needed to tame a chili."""
BANDS = [(0, "none"), (100, "mild"), (2500, "medium"), (30000, "hot"), (100000, "very hot"), (350000, "extreme")]


def band(shu: int) -> str:
    label = BANDS[0][1]
    for floor, name in BANDS:
        if shu >= floor:
            label = name
    return label


def dilution(shu: float, target: float) -> float:
    """Parts of bland base per part of chili to bring heat down to `target` SHU."""
    return max(shu / target - 1, 0)


if __name__ == "__main__":
    for name, shu in [("bell", 0), ("jalapeno", 5000), ("habanero", 250000), ("ghost", 1000000)]:
        print(f"{name:9} {shu:>8} SHU  {band(shu):9} dilute to 2500: 1:{dilution(shu, 2500):.0f}")
