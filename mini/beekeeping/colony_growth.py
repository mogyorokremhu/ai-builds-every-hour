"""Simple honeybee colony population model over a season."""


def simulate(weeks: int = 40, queen_eggs: int = 1500, worker_life: int = 6, start: int = 10000):
    """Return weekly adult-worker population using an egg-to-adult pipeline (3 weeks)."""
    pipeline = [queen_eggs * 7 // 7] * 3
    pop = start
    history = []
    for w in range(weeks):
        # egg laying follows a seasonal curve peaking mid-season
        season = max(0.1, 1 - abs(w - weeks / 2) / (weeks / 2))
        emerging = int(pipeline.pop(0) * 7 * season)
        pipeline.append(queen_eggs)
        deaths = pop // worker_life
        pop = max(0, pop + emerging - deaths)
        history.append(pop)
    return history


def main() -> None:
    h = simulate()
    peak = max(h)
    for w, p in enumerate(h):
        if w % 2 == 0:
            print(f"wk{w:02d} {p:6d} " + "#" * (p * 40 // peak))
    print("peak:", peak, "at week", h.index(peak))


if __name__ == "__main__":
    main()
