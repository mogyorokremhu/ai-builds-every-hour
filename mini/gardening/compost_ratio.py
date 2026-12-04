"""Carbon:nitrogen ratio of a compost mix (target about 25-30:1)."""

MATERIALS = {  # name: C:N ratio
    "grass clippings": 20, "kitchen scraps": 15, "coffee grounds": 20,
    "dry leaves": 60, "straw": 80, "cardboard": 350, "sawdust": 400,
}


def mix_ratio(parts: dict[str, float]) -> float:
    """Weighted C:N for parts given as {material: weight}.

    Each part is a weight; carbon = weight * ratio / (ratio + 1), nitrogen = weight / (ratio + 1).
    """
    carbon = sum(w * MATERIALS[m] / (MATERIALS[m] + 1) for m, w in parts.items())
    nitrogen = sum(w / (MATERIALS[m] + 1) for m, w in parts.items())
    return carbon / nitrogen


def main() -> None:
    for mix in ({"grass clippings": 3, "dry leaves": 1}, {"kitchen scraps": 2, "straw": 1},
                {"grass clippings": 4, "cardboard": 1}):
        print(f"{mix} -> C:N {mix_ratio(mix):.1f}")


if __name__ == "__main__":
    main()
