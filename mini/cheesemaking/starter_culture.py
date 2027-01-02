"""Starter culture dose and acidification timeline for mesophilic cultures."""

def culture_grams(milk_l: float, g_per_100l: float = 2.0) -> float:
    """Direct-set culture grams for a vat (default 2 g per 100 L)."""
    return milk_l * g_per_100l / 100


def ripening_hours(temp_c: float) -> float:
    """Rough pre-renneting ripening time; halves for about every +6 C above 20 C."""
    if not 15 <= temp_c <= 40:
        raise ValueError("temperature outside 15-40 C")
    return 1.0 * 2 ** ((20 - temp_c) / 6) * 1.5


if __name__ == "__main__":
    print(f"{culture_grams(50):.2f} g for 50 L")
    for t in (20, 26, 32):
        print(f"{t} C: ~{ripening_hours(t):.2f} h")
    assert culture_grams(100) == 2.0
    print("ok")
