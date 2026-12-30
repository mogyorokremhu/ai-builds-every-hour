"""Steel colour vs temperature as seen in a dim forge (approximate, in degrees C)."""
CHART = [(480, "faint red"), (650, "dark red"), (760, "cherry red"), (870, "bright red"),
         (930, "orange"), (1000, "yellow-orange"), (1100, "yellow"), (1200, "light yellow"), (1300, "white")]


def colour_at(temp_c: float) -> str:
    """Colour name for a temperature; below the first entry the steel is not glowing."""
    name = "no glow"
    for t, c in CHART:
        if temp_c >= t:
            name = c
    return name


def forging_window(carbon_pct: float) -> tuple[int, int]:
    """Rough (low, high) forging temperatures; higher carbon steel burns sooner."""
    return (800, int(1250 - 120 * carbon_pct))


if __name__ == "__main__":
    for t in (400, 700, 900, 1150):
        print(t, colour_at(t))
    print("1% carbon window:", forging_window(1.0))
