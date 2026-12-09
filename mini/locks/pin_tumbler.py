"""Pin-tumbler lock model: keyspace, bitting and master-key counts."""
from itertools import product


def keyspace(pins: int, depths: int) -> int:
    """Total possible bittings (before manufacturer restrictions)."""
    return depths ** pins


def valid_keys(pins: int, depths: int, max_step: int) -> int:
    """Keys whose adjacent cuts differ by at most max_step (MACS rule)."""
    count = 0
    for key in product(range(depths), repeat=pins):
        if all(abs(a - b) <= max_step for a, b in zip(key, key[1:])):
            count += 1
    return count


def master_keyed(pins: int, depths: int, master_pins: int = 2) -> int:
    """Number of distinct keys that open a lock when `master_pins` chambers have two shear lines."""
    return depths ** (pins - master_pins) * (2 ** master_pins)


if __name__ == "__main__":
    for p in (4, 5, 6):
        print(f"{p} pins, 10 depths: {keyspace(p, 10):>9,} keys, MACS 7: {valid_keys(p, 10, 7):>7,}")
    print("master-keyed 5 pins:", master_keyed(5, 10), "keys open one lock")
