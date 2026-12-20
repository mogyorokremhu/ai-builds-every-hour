"""Convert oktas of sky cover to a METAR-style cover code and a text sky strip."""

CODES = [(0, "SKC"), (2, "FEW"), (4, "SCT"), (7, "BKN"), (8, "OVC")]


def cover_code(oktas: int) -> str:
    """Map 0-8 oktas to SKC/FEW/SCT/BKN/OVC."""
    if not 0 <= oktas <= 8:
        raise ValueError("oktas must be 0..8")
    for limit, code in CODES:
        if oktas <= limit:
            return code
    return "OVC"


def strip(oktas: int) -> str:
    return "".join("#" if i < oktas else "." for i in range(8))


def main() -> None:
    for o in range(9):
        print(f"{o} oktas  [{strip(o)}]  {cover_code(o)}")


if __name__ == "__main__":
    main()
