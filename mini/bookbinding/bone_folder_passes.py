"""How many bone-folder passes a crease needs, by paper weight (gsm)."""


def passes(gsm: int) -> int:
    """Heavier paper needs more firm passes to set a sharp crease."""
    if gsm <= 0:
        raise ValueError("gsm must be positive")
    return 1 if gsm < 90 else 2 if gsm < 150 else 3 if gsm < 250 else 4


if __name__ == "__main__":
    for g in (60, 90, 120, 200, 300):
        print(f"{g:>3} gsm -> {passes(g)} pass(es)")
    assert passes(80) == 1 and passes(300) == 4
