"""Shackle sizing: pick the smallest shackle whose working load limit covers the peak anchor load."""
WLL_KG = {"6mm": 250, "8mm": 500, "10mm": 750, "12mm": 1000, "16mm": 2000}


def pick_shackle(peak_load_kg: float, safety: float = 2.0) -> str | None:
    need = peak_load_kg * safety
    for name, wll in WLL_KG.items():
        if wll >= need:
            return name
    return None


def main() -> None:
    for load in (100, 300, 800, 1500):
        print(f"{load:>4} kg peak -> {pick_shackle(load)}")
    assert pick_shackle(100) == "6mm"
    assert pick_shackle(5000) is None


if __name__ == "__main__":
    main()
