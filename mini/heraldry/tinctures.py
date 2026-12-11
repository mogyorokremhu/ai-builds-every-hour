"""Heraldic tinctures and the rule of tincture (no metal on metal, no colour on colour)."""
METALS = {"or": "#e6b800", "argent": "#f2f2f2"}
COLOURS = {"gules": "#c8102e", "azure": "#1d4e9e", "vert": "#1f7a3a", "sable": "#111111", "purpure": "#6a2c91"}
ALL = {**METALS, **COLOURS}


def kind(t: str) -> str:
    return "metal" if t in METALS else "colour" if t in COLOURS else "unknown"


def obeys_rule(field: str, charge: str) -> bool:
    """True if a charge may sit on a field without breaking the rule of tincture."""
    return kind(field) != kind(charge) and "unknown" not in (kind(field), kind(charge))


if __name__ == "__main__":
    for f in ALL:
        ok = [c for c in ALL if obeys_rule(f, c)]
        print(f"{f:8} -> {', '.join(ok)}")
