"""Curd cut size: curd cube size in mm for each cheese style (smaller = drier cheese)."""

CUTS = {"feta": 20, "cheddar": 10, "gouda": 8, "parmesan": 3}


def cut_mm(style: str) -> int:
    if style not in CUTS:
        raise KeyError(f"unknown style {style!r}; choose from {sorted(CUTS)}")
    return CUTS[style]


def moisture_rank() -> list[str]:
    """Styles ordered from wettest to driest (largest cut first)."""
    return sorted(CUTS, key=lambda s: -CUTS[s])


if __name__ == "__main__":
    for s in moisture_rank():
        print(f"{s:9} {cut_mm(s):>2} mm")
    assert moisture_rank()[0] == "feta" and moisture_rank()[-1] == "parmesan"
    print("ok")
