"""Minimum headway on a line: how many trains per hour a signalling block layout allows."""


def min_headway_s(block_m: float, train_len_m: float, speed_kmh: float, dwell_s: float = 0.0, blocks_clear: int = 2) -> float:
    """Headway when a follower needs `blocks_clear` free blocks ahead; dwell time adds at stations."""
    v = speed_kmh / 3.6
    return (blocks_clear * block_m + train_len_m) / v + dwell_s


def trains_per_hour(headway_s: float) -> int:
    return int(3600 // headway_s)


if __name__ == "__main__":
    for block in (500, 1000, 2000):
        h = min_headway_s(block, 200, 100, dwell_s=30)
        print(f"block {block:4d} m: headway {h:6.1f} s -> {trains_per_hour(h)} trains/h")
