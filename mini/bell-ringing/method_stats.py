"""Statistics for a touch: how far each bell travels and how long it leads/lies behind."""
from plain_hunt import plain_hunt


def bell_stats(rows: list[tuple[int, ...]]) -> dict[int, dict[str, int]]:
    """Per bell: total places moved, blows at lead (position 0) and behind (last)."""
    n = len(rows[0])
    stats = {b: {"travel": 0, "lead": 0, "behind": 0} for b in rows[0]}
    for i, row in enumerate(rows):
        stats[row[0]]["lead"] += 1
        stats[row[-1]]["behind"] += 1
        if i:
            prev = rows[i - 1]
            for b in row:
                stats[b]["travel"] += abs(row.index(b) - prev.index(b))
    return stats


if __name__ == "__main__":
    for b, s in bell_stats(plain_hunt(6)).items():
        print(f"bell {b}: {s}")
