"""Compare fishing knot retention (percent of line breaking strength) and pick the best for a line type."""
KNOTS = {
    "palomar": {"mono": 95, "fluoro": 90, "braid": 90},
    "improved clinch": {"mono": 92, "fluoro": 85, "braid": 70},
    "uni": {"mono": 90, "fluoro": 88, "braid": 85},
    "san diego jam": {"mono": 88, "fluoro": 90, "braid": 80},
    "trilene": {"mono": 90, "fluoro": 85, "braid": 60},
}

def best_knot(line: str) -> tuple[str, int]:
    """Return the knot with the highest retention for a line type."""
    return max(((k, v[line]) for k, v in KNOTS.items()), key=lambda kv: kv[1])

def effective_strength(test_lb: float, knot: str, line: str) -> float:
    return round(test_lb * KNOTS[knot][line] / 100, 1)

if __name__ == "__main__":
    for line in ("mono", "fluoro", "braid"):
        k, pct = best_knot(line)
        print(f"{line:7s} best: {k} ({pct}%) -> 20 lb line holds {effective_strength(20, k, line)} lb")
