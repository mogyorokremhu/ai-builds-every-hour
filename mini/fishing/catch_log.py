"""Tiny catch log: record fish, total weight, and the best fish per species."""
from collections import defaultdict

def summarize(catches: list[tuple[str, float]]) -> dict[str, dict[str, float]]:
    out: dict[str, dict[str, float]] = defaultdict(lambda: {"count": 0, "total_kg": 0.0, "best_kg": 0.0})
    for species, kg in catches:
        s = out[species]
        s["count"] += 1
        s["total_kg"] = round(s["total_kg"] + kg, 3)
        s["best_kg"] = max(s["best_kg"], kg)
    return dict(out)

if __name__ == "__main__":
    for sp, d in summarize([("pike", 3.2), ("perch", 0.4), ("pike", 5.1), ("perch", 0.6)]).items():
        print(sp, d)
