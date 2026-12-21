"""Letter proportions in nib widths for common calligraphy hands."""

HANDS = {
    # name: (x-height, ascender, descender) in nib widths
    "foundational": (4, 3, 3),
    "italic": (5, 3, 3),
    "uncial": (3.5, 2.5, 2.5),
    "carolingian": (4, 3, 3),
    "gothic textura": (5, 2, 2),
}


def heights(hand: str, nib_mm: float) -> dict:
    """Return x-height, ascender, descender and total line height in mm."""
    x, a, d = HANDS[hand]
    return {"x": x * nib_mm, "asc": a * nib_mm, "desc": d * nib_mm,
            "line": (x + a + d) * nib_mm}


if __name__ == "__main__":
    nib = 2.0
    print(f"Nib width {nib} mm")
    for h in HANDS:
        r = heights(h, nib)
        print(f"{h:15s} x={r['x']:5.1f}  asc={r['asc']:4.1f}  desc={r['desc']:4.1f}  line={r['line']:5.1f} mm")
