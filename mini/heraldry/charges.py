"""Common heraldic charges (animals and objects) with their blazon attitude terms."""

CHARGES = {
    "lion": ["rampant", "passant", "sejant", "couchant", "statant"],
    "eagle": ["displayed", "volant", "rising"],
    "stag": ["trippant", "lodged", "springing"],
    "boar": ["passant", "statant"],
    "dragon": ["rampant", "passant", "volant"],
    "fish": ["haurient", "naiant", "embowed"],
    "star": ["of six points", "mullet", "estoile"],
}


def describe(charge: str, attitude: str, tincture: str = "or") -> str:
    """Return a blazon phrase such as 'a lion rampant or'."""
    if charge not in CHARGES:
        raise ValueError(f"unknown charge {charge!r}")
    if attitude not in CHARGES[charge]:
        raise ValueError(f"{charge} cannot be {attitude}; try {', '.join(CHARGES[charge])}")
    article = "an" if charge[0] in "aeiou" else "a"
    return f"{article} {charge} {attitude} {tincture}"


if __name__ == "__main__":
    for c, atts in CHARGES.items():
        print(f"{c:7} {', '.join(atts)}")
    print(describe("eagle", "displayed", "sable"))
