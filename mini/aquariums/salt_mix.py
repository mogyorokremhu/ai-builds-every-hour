"""Marine salt mixing: grams of salt for a target salinity, and specific gravity conversion."""


def grams_salt(volume_l: float, target_ppt: float = 35.0, g_per_l_at_35: float = 36.0) -> float:
    """Grams of salt mix needed for volume_l at target_ppt (scaled from the mix's 35 ppt dosage)."""
    return volume_l * g_per_l_at_35 * target_ppt / 35.0


def ppt_to_sg(ppt: float) -> float:
    """Approximate specific gravity at 25 C."""
    return 1 + ppt * 0.00075


if __name__ == "__main__":
    print(f"50 L at 35 ppt: {grams_salt(50):.0f} g, SG {ppt_to_sg(35):.4f}")
    print(f"50 L at 30 ppt (FOWLR low end): {grams_salt(50, 30):.0f} g")
