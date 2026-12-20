"""Classify a cloud genus from height band, appearance and precipitation."""


def classify(base_m: float, towering: bool, layered: bool, precip: bool) -> str:
    """Return a cloud genus name from simple observations."""
    if towering:
        return "cumulonimbus" if precip else "cumulus (congestus)"
    if base_m >= 6000:
        return "cirrostratus" if layered else "cirrus"
    if base_m >= 2000:
        return "altostratus" if layered else "altocumulus"
    if precip:
        return "nimbostratus" if layered else "stratocumulus (drizzling)"
    return "stratus" if layered else "cumulus"


def main() -> None:
    cases = [(7000, False, False, False), (3000, False, True, False),
             (800, False, True, True), (900, True, False, True), (1200, False, False, False)]
    for base, tower, layer, rain in cases:
        print(f"base {base:>5} m tower={tower!s:5} layer={layer!s:5} rain={rain!s:5} -> {classify(base, tower, layer, rain)}")


if __name__ == "__main__":
    main()
