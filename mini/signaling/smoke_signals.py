"""Smoke signals: encode a message as puffs and pauses, then decode it again."""
# Simple agreed code: 1 puff = "yes/all well", 2 = "attention", 3 = "danger/help".
MEANING = {1: "all is well", 2: "attention, come here", 3: "danger, help"}
PUFF = 1.0      # seconds a blanket is lifted
GAP = 0.6       # seconds between puffs of one signal
PAUSE = 2.5     # seconds between signals


def encode(counts: list[int]) -> list[tuple[str, float]]:
    """Turn puff counts into a timeline of ('puff'|'gap'|'pause', seconds)."""
    out: list[tuple[str, float]] = []
    for i, n in enumerate(counts):
        if n not in MEANING:
            raise ValueError(f"unknown signal {n}")
        for j in range(n):
            out.append(("puff", PUFF))
            if j < n - 1:
                out.append(("gap", GAP))
        if i < len(counts) - 1:
            out.append(("pause", PAUSE))
    return out


def decode(timeline: list[tuple[str, float]]) -> list[int]:
    """Count puffs between pauses."""
    counts, run = [], 0
    for kind, _ in timeline:
        if kind == "puff":
            run += 1
        elif kind == "pause":
            counts.append(run)
            run = 0
    if run:
        counts.append(run)
    return counts


def strip(timeline: list[tuple[str, float]]) -> str:
    return "".join("^" if k == "puff" else "." if k == "gap" else "   " for k, _ in timeline)


if __name__ == "__main__":
    msg = [2, 1, 3]
    tl = encode(msg)
    print(strip(tl), f"({sum(s for _, s in tl):.1f}s)")
    print([MEANING[c] for c in decode(tl)])
