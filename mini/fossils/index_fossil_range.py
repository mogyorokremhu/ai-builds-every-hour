"""Index fossils: find the overlap of species ranges (million years ago) to date a rock layer."""

SPECIES = {
    "Olenellus": (521, 509),
    "Paradoxides": (513, 497),
    "Isograptus": (480, 470),
    "Dicranograptus": (472, 455),
    "Tyrannosaurus": (68, 66),
}


def overlap(names):
    """Return (oldest, youngest) Ma shared by all given species, or None if they never coexisted."""
    hi = min(SPECIES[n][0] for n in names)
    lo = max(SPECIES[n][1] for n in names)
    return (hi, lo) if hi >= lo else None


if __name__ == "__main__":
    for combo in (["Olenellus", "Paradoxides"], ["Isograptus", "Dicranograptus"], ["Olenellus", "Isograptus"]):
        r = overlap(combo)
        print(" + ".join(combo), "->", f"{r[0]}-{r[1]} Ma" if r else "never coexisted")
