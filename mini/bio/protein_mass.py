"""Average molecular mass of a protein from its one-letter sequence."""

RESIDUE = {
    "G": 57.0519, "A": 71.0788, "S": 87.0782, "P": 97.1167, "V": 99.1326,
    "T": 101.1051, "C": 103.1388, "L": 113.1594, "I": 113.1594, "N": 114.1038,
    "D": 115.0886, "Q": 128.1307, "K": 128.1741, "E": 129.1155, "M": 131.1926,
    "H": 137.1411, "F": 147.1766, "R": 156.1875, "Y": 163.1760, "W": 186.2132,
}
WATER = 18.0153


def mass(protein: str) -> float:
    return round(sum(RESIDUE[a] for a in protein.upper()) + WATER, 3)


if __name__ == "__main__":
    assert mass("G") == round(57.0519 + WATER, 3)
    assert mass("MAGW") == 463.552
    print("protein_mass ok", mass("MKTAYIAK"))
