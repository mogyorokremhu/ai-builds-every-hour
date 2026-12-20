"""Impaling two coats: counts how many tinctures clash under the rule of tincture."""
from tinctures import obeys_rule


def clashes(arms: list[tuple[str, str]]) -> list[tuple[str, str]]:
    """arms is a list of (field, charge); return the pairs that break the rule."""
    return [(f, c) for f, c in arms if not obeys_rule(f, c)]


if __name__ == "__main__":
    sample = [("azure", "or"), ("gules", "azure"), ("argent", "sable")]
    bad = clashes(sample)
    print(f"{len(bad)} of {len(sample)} break the rule: {bad}")
