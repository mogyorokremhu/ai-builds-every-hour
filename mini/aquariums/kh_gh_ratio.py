"""Check KH/GH balance for a tank and say which species group it suits."""

GROUPS = {
    "soft-water tetras": (0, 4, 1, 6),
    "community": (3, 8, 4, 12),
    "livebearers": (8, 15, 10, 20),
    "rift-lake cichlids": (10, 18, 12, 25),
}


def suitable(kh: float, gh: float) -> list[str]:
    """Groups whose (kh_min, kh_max, gh_min, gh_max) ranges contain the readings (degrees dH)."""
    return [n for n, (a, b, c, d) in GROUPS.items() if a <= kh <= b and c <= gh <= d]


def advice(kh: float, gh: float) -> str:
    if kh < 2:
        return "KH very low: pH may crash; add buffer."
    if gh and kh / gh > 1.5:
        return "KH high versus GH: check for carbonate-only hardening."
    return "Balanced."


if __name__ == "__main__":
    for kh, gh in ((2, 4), (5, 8), (12, 15), (1, 3)):
        print(f"KH {kh} GH {gh}: {suitable(kh, gh) or 'none'} - {advice(kh, gh)}")
