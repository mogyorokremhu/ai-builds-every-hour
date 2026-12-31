"""Lichen biomonitoring: an index of atmospheric purity from species counts by pollution tolerance."""

def purity_index(sensitive: int, tolerant: int, resistant: int) -> float:
    """Weighted 0-100 score: sensitive species count most; no lichens at all scores 0."""
    total = sensitive + tolerant + resistant
    if total == 0:
        return 0.0
    return round(100 * (3 * sensitive + 2 * tolerant + resistant) / (3 * total), 1)

if __name__ == "__main__":
    assert purity_index(0, 0, 0) == 0.0
    assert purity_index(5, 0, 0) == 100.0
    assert purity_index(0, 0, 4) == 33.3
    print("clean site:", purity_index(6, 3, 1), " city street:", purity_index(0, 1, 5))
