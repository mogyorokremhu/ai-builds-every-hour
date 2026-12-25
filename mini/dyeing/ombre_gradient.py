"""Plan a dip-dye ombre: how deep to dip each band and how long, as an ASCII swatch."""
SHADES = " .:-=+*#%@"


def plan(bands=8, total_minutes=40, dye_strength=1.0):
    """Each band is dipped for a share of the time growing towards the tip; returns minutes per band."""
    weights = [(i + 1) ** 1.5 for i in range(bands)]
    scale = total_minutes / sum(weights)
    return [round(w * scale * dye_strength, 1) for w in weights]


def swatch(minutes, width=12):
    peak = max(minutes)
    rows = []
    for m in minutes:
        ch = SHADES[min(len(SHADES) - 1, int(m / peak * (len(SHADES) - 1)))]
        rows.append(ch * width + f"  {m:5.1f} min")
    return rows


if __name__ == "__main__":
    print("\n".join(swatch(plan())))
