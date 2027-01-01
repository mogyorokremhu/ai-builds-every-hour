"""Folded length of an extension ladder made of equal overlapping sections."""


def folded_length(sections: int, section_m: float) -> float:
    """Closed length: one section (the others nest alongside)."""
    return section_m if sections > 0 else 0.0


def extended_length(sections: int, section_m: float, overlap_m: float = 0.9) -> float:
    """Working length with the required overlap between sections."""
    if sections < 1:
        return 0.0
    return sections * section_m - (sections - 1) * overlap_m


def sections_needed(target_m: float, section_m: float, overlap_m: float = 0.9) -> int:
    n = 1
    while extended_length(n, section_m, overlap_m) < target_m:
        n += 1
    return n


if __name__ == "__main__":
    for target in (4, 6, 8, 10):
        n = sections_needed(target, 3.0)
        print(f"{target} m reach: {n} sections of 3 m, extended {extended_length(n, 3.0):.1f} m, folded {folded_length(n, 3.0):.1f} m")
