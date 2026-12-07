"""Swarm-risk score for a hive from simple inspection observations."""


def swarm_risk(frames_filled: int, total_frames: int, queen_cells: int, drones_seen: bool, weeks_since_split: int) -> int:
    """Return a 0-100 swarm risk score."""
    crowd = 40 * frames_filled // max(1, total_frames)
    cells = min(35, queen_cells * 12)
    drones = 10 if drones_seen else 0
    age = min(15, weeks_since_split)
    return min(100, crowd + cells + drones + age)


def advice(score: int) -> str:
    if score >= 70:
        return "split now"
    if score >= 40:
        return "add supers / inspect weekly"
    return "fine"


def main() -> None:
    cases = [(4, 10, 0, False, 2), (8, 10, 1, True, 6), (10, 10, 3, True, 12)]
    for c in cases:
        s = swarm_risk(*c)
        print(c, "->", s, advice(s))


if __name__ == "__main__":
    main()
