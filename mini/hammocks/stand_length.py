"""Free-standing hammock stand: minimum frame length for a hammock. Run: python stand_length.py."""


def stand_span(hammock_len_m: float, ridge_ratio: float = 0.83, extra_m: float = 0.3) -> float:
    """Distance between stand posts: ridgeline length plus clearance for the end hardware."""
    return hammock_len_m * ridge_ratio + extra_m


if __name__ == "__main__":
    for length in (2.5, 3.0, 3.5, 4.0):
        print(f"hammock {length:.1f} m -> posts {stand_span(length):.2f} m apart")
