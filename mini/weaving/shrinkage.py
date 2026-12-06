"""Loom-to-finished size from take-up and shrinkage percentages."""


def finished(loom_width: float, loom_length: float, width_shrink: float = 0.10,
             length_shrink: float = 0.15) -> tuple[float, float]:
    return loom_width * (1 - width_shrink), loom_length * (1 - length_shrink)


def loom_needed(target_width: float, target_length: float, width_shrink: float = 0.10,
                length_shrink: float = 0.15) -> tuple[float, float]:
    return target_width / (1 - width_shrink), target_length / (1 - length_shrink)


if __name__ == "__main__":
    print("loom 24x80 ->", tuple(round(x, 1) for x in finished(24, 80)))
    print("for 20x60 finished, weave", tuple(round(x, 1) for x in loom_needed(20, 60)))
