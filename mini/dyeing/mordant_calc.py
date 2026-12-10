"""Mordant weights for natural dyeing, as % of fibre weight."""
MORDANTS = {
    "alum": (15.0, "protein fibres (wool, silk)"),
    "alum_cellulose": (20.0, "cotton/linen, after a tannin bath"),
    "tannin": (8.0, "cotton/linen pre-treatment"),
    "iron": (2.0, "saddening: darkens colours, use sparingly"),
}


def mordant_grams(fibre_g: float, kind: str) -> float:
    """Grams of mordant for ``fibre_g`` grams of dry fibre."""
    try:
        pct = MORDANTS[kind][0]
    except KeyError:
        raise ValueError(f"unknown mordant {kind!r}; choose from {sorted(MORDANTS)}") from None
    return fibre_g * pct / 100


if __name__ == "__main__":
    for kind, (pct, note) in MORDANTS.items():
        print(f"{kind:15} {pct:4.1f}%  {mordant_grams(300, kind):5.1f} g per 300 g  — {note}")
