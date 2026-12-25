"""Temper colour chart for steel: oxide film colour by temperature."""
CHART = [(200, "faint straw"), (230, "light straw"), (245, "dark straw"), (260, "brown"),
         (270, "purple"), (285, "violet"), (300, "dark blue"), (320, "pale blue")]


def colour_at(temp_c: float) -> str:
    """Colour of the oxide film at the given temperature."""
    if temp_c < CHART[0][0]:
        return "bright metal"
    name = CHART[0][1]
    for t, c in CHART:
        if temp_c >= t:
            name = c
    return name


USE = {"light straw": "razors", "dark straw": "chisels", "brown": "axes", "purple": "swords",
       "dark blue": "springs"}

if __name__ == "__main__":
    for t in (150, 230, 260, 300, 330):
        c = colour_at(t)
        print(f"{t}C {c:14} {USE.get(c, '')}")
