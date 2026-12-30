"""Peg holding power in different soils (rough kN per peg, 20 cm peg)."""
SOIL_KN = {"sand": 0.15, "loam": 0.45, "clay": 0.7, "frozen": 1.2}


def pegs_needed(pull_n: float, soil: str, safety: float = 2.0) -> int:
    """Pegs required so that safety * pull stays under holding power."""
    hold = SOIL_KN[soil] * 1000
    return max(1, -int(-(pull_n * safety) // hold))


if __name__ == "__main__":
    for soil in SOIL_KN:
        print(f"{soil}: {pegs_needed(900, soil)} pegs for 900 N")
