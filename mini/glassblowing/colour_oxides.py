"""Metal oxide colourants for glass: pick an oxide for a target colour and dose per kg of batch."""
from __future__ import annotations

OXIDES = {
    "cobalt oxide": ("deep blue", 0.02, 0.2),
    "copper oxide": ("turquoise / red (reduced)", 0.5, 3.0),
    "iron oxide": ("green / amber", 0.2, 2.0),
    "manganese dioxide": ("purple (decolouriser at low dose)", 0.1, 2.0),
    "chromium oxide": ("emerald green", 0.1, 1.0),
    "gold chloride": ("cranberry red", 0.01, 0.05),
    "selenium": ("pink / orange", 0.05, 0.5),
}


def find(colour_word: str) -> list[str]:
    """Oxides whose colour description contains the word."""
    w = colour_word.lower()
    return [k for k, (c, _, _) in OXIDES.items() if w in c]


def dose_grams(oxide: str, batch_kg: float, strength: float = 0.5) -> float:
    """Grams of oxide for a batch; strength 0..1 interpolates between light and deep tint."""
    _, lo, hi = OXIDES[oxide]
    return round((lo + (hi - lo) * strength) * 10 * batch_kg, 2)  # table is wt% of batch


if __name__ == "__main__":
    for c in ("blue", "green", "red"):
        for o in find(c):
            print(c, "->", o, dose_grams(o, 5), "g per 5 kg")
