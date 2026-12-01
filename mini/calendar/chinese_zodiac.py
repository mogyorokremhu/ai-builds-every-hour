"""Chinese zodiac animal, element and yin/yang for a year (approximate: ignores lunar new year)."""
ANIMALS = ["Rat", "Ox", "Tiger", "Rabbit", "Dragon", "Snake", "Horse", "Goat", "Monkey", "Rooster", "Dog", "Pig"]
ELEMENTS = ["Wood", "Fire", "Earth", "Metal", "Water"]


def zodiac(year: int) -> tuple[str, str, str]:
    """Return (element, polarity, animal) from the sexagenary cycle (year 4 = Wood Rat)."""
    animal = ANIMALS[(year - 4) % 12]
    element = ELEMENTS[((year - 4) % 10) // 2]
    polarity = "Yang" if (year - 4) % 2 == 0 else "Yin"
    return element, polarity, animal


def cycle_position(year: int) -> int:
    """Position 1..60 in the sexagenary cycle."""
    return (year - 4) % 60 + 1


if __name__ == "__main__":
    assert zodiac(1984) == ("Wood", "Yang", "Rat")
    assert zodiac(2000) == ("Metal", "Yang", "Dragon")
    assert zodiac(2024) == ("Wood", "Yang", "Dragon")
    assert cycle_position(1984) == 1 and cycle_position(2043) == 60
    for y in range(2020, 2032):
        e, p, a = zodiac(y)
        print(y, p, e, a, f"(#{cycle_position(y)})")
    print("self-checks ok")
