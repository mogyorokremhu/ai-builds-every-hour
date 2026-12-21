"""Rough rope working-load estimates from diameter, material and safety factor."""

# Approximate breaking strength in kN for a 1 cm (10 mm) three-strand rope.
MATERIAL_KN_PER_CM2 = {"manila": 3.5, "hemp": 3.0, "nylon": 11.0, "polyester": 9.0, "polypropylene": 6.5}


def breaking_strength_kn(material: str, diameter_cm: float) -> float:
    """Breaking strength scales with cross-section area (diameter squared)."""
    return MATERIAL_KN_PER_CM2[material] * diameter_cm ** 2


def working_load_kn(material: str, diameter_cm: float, safety_factor: float = 8.0) -> float:
    """Safe working load: breaking strength divided by a safety factor."""
    return breaking_strength_kn(material, diameter_cm) / safety_factor


if __name__ == "__main__":
    for mat in MATERIAL_KN_PER_CM2:
        print(f"{mat:14s} 12 mm: break {breaking_strength_kn(mat, 1.2):5.1f} kN, work {working_load_kn(mat, 1.2):4.2f} kN")
