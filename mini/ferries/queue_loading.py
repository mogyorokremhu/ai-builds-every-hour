"""Car-ferry loading: pack vehicles of given lengths into lanes (first-fit decreasing)."""


def load(vehicles: list[float], lanes: int, lane_len: float):
    free = [lane_len] * lanes
    placed = [[] for _ in range(lanes)]
    left = []
    for v in sorted(vehicles, reverse=True):
        for i in range(lanes):
            if free[i] >= v:
                free[i] -= v
                placed[i].append(v)
                break
        else:
            left.append(v)
    return placed, left


if __name__ == "__main__":
    placed, left = load([4.5, 4.2, 12.0, 5.0, 3.8, 7.5, 4.4, 6.0, 4.1], 3, 15.0)
    for i, p in enumerate(placed):
        print(f"lane {i + 1}: {p} = {sum(p):.1f} m")
    print("left on the quay:", left)
    assert sum(map(sum, placed)) + sum(left) == 51.5
