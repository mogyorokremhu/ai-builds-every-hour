"""Sort fragrance ingredients into top / heart / base notes by evaporation time."""

INGREDIENTS = {
    "bergamot": 1, "lemon": 1, "lavender": 2, "rose": 3, "jasmine": 3,
    "cedarwood": 5, "sandalwood": 6, "vanilla": 7, "musk": 8, "amber": 8,
}  # approximate hours the note stays noticeable on skin


def tier(hours: float) -> str:
    """Return the note tier for an ingredient lasting `hours`."""
    if hours <= 2:
        return "top"
    return "heart" if hours <= 5 else "base"


def pyramid(ingredients: dict[str, float]) -> dict[str, list[str]]:
    """Group ingredient names by tier, shortest-lived first."""
    out: dict[str, list[str]] = {"top": [], "heart": [], "base": []}
    for name, hours in sorted(ingredients.items(), key=lambda kv: kv[1]):
        out[tier(hours)].append(name)
    return out


if __name__ == "__main__":
    for level, names in pyramid(INGREDIENTS).items():
        print(f"{level:5}: {', '.join(names)}")
